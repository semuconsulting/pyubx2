"""
ubxmessage.py

Main UBX Message Protocol Class.

Created on 26 Sep 2020

:author: semuadmin (Steve Smith)
:copyright: semuadmin © 2020
:license: BSD 3-Clause
"""

# pylint: disable=invalid-name, too-many-instance-attributes

import struct
from typing import Literal

from pyubx2.exceptions import UBXMessageError, UBXTypeError
from pyubx2.ubxhelpers import (
    ATTMETA,
    attsiz,
    bytes2val,
    calc_checksum,
    cfgkey2name,
    cfgname2key,
    escapeall,
    gnss2str,
    itow2utc,
    msgclass2bytes,
    msgstr2bytes,
    nomval,
    sigid2str,
    val2bytes,
)
from pyubx2.ubxtypes_core import (
    BITFIELD,
    CH,
    GET,
    GROUP,
    PMPLEN,
    POLL,
    SCALROUND,
    SET,
    U1,
    U2,
    U4,
    UBX_CLASSES,
    UBX_HDR,
    UBX_MSGIDS,
    VARIABLE,
)
from pyubx2.ubxtypes_get import UBX_PAYLOADS_GET
from pyubx2.ubxtypes_poll import UBX_PAYLOADS_POLL
from pyubx2.ubxtypes_set import UBX_PAYLOADS_SET
from pyubx2.ubxvariants import VARIANTS

# Cache of pre-computed bitfield layouts, keyed by id() of the (static, module-level)
# bitfield definition dict. The dict itself is stored alongside to guarantee that
# its id cannot be recycled while the cache entry exists.
_BITPLANS = {}


def _bitplan(bdict: dict) -> tuple:
    """
    Get (or build) the flattened layout of a bitfield definition:
    a tuple of (key, size in bits, mask, scale, store) for each flag.

    :param dict bdict: bitfield definition e.g. {"flagA": U1, "reserved0": U3, ...}
    :return: tuple of (key, atts, mask, ares, store)
    :rtype: tuple
    """

    ent = _BITPLANS.get(id(bdict))
    if ent is None or ent[0] is not bdict:
        plan = []
        for key, keyt in bdict.items():
            ares = 1
            if isinstance(keyt, tuple):
                ares = keyt[1]
                keyt = keyt[0]
            atts = attsiz(keyt)
            plan.append((key, atts, (1 << atts) - 1, ares, key[0:8] != "reserved"))
        ent = (bdict, tuple(plan))
        _BITPLANS[id(bdict)] = ent
    return ent[1]


# Cache of pre-computed parsing plans for payload definition dicts, keyed as _BITPLANS.
_ATTPLANS = {}
_K_INT, _K_BIT, _K_OTHER, _K_FLT, _K_RAW = 0, 1, 2, 3, 4  # plan entry kinds
_INTTYPES = ("U", "I", "E", "L")


def _attplan(adict: dict) -> tuple:
    """
    Get (or build) the parsing plan for a payload (or repeating group) definition:
    a tuple of (kind, name, definition, p1, p2, p3) for each attribute.

    Fixed-size integer attributes (kind 0) and bitfields (kind 1) are decoded
    inline when streaming. Anything else (strings, floats, arrays, high precision
    pairs, nested groups, variable size) is kind 2 and is delegated to the
    general-purpose methods, so behaviour (including errors) is unchanged.

    :param dict adict: payload or group definition
    :return: tuple of (kind, anam, adef, p1, p2, p3)
    :rtype: tuple
    """

    ent = _ATTPLANS.get(id(adict))
    if ent is None or ent[0] is not adict:
        plan = []
        for anam, adef in adict.items():
            entry = (_K_OTHER, anam, adef, None, None, None)
            try:
                sfx4 = anam[-4:]
                if sfx4 == BITFIELD:
                    btyp, bdict = adef
                    entry = (
                        _K_BIT,
                        anam,
                        adef,
                        ATTMETA[btyp][1],
                        _bitplan(bdict),
                        None,
                    )
                elif sfx4 != GROUP and anam[0:3] != "_HP":
                    ares = 1
                    atype = adef
                    if isinstance(adef, tuple):
                        atype, ares = adef
                    atyp = atype[0:1]
                    if atype not in (CH, PMPLEN):
                        asiz = ATTMETA[atype][1]
                        if atyp in _INTTYPES:
                            entry = (_K_INT, anam, adef, asiz, atyp == "I", ares)
                        elif atyp == "R":
                            fmt = "<f" if asiz == 4 else "<d"
                            entry = (
                                _K_FLT,
                                anam,
                                adef,
                                asiz,
                                struct.Struct(fmt).unpack,
                                ares,
                            )
                        elif atyp in ("X", "C") and ares == 1:
                            entry = (_K_RAW, anam, adef, asiz, None, None)
            except (KeyError, TypeError, ValueError):
                entry = (_K_OTHER, anam, adef, None, None, None)
            plan.append(entry)
        ent = (adict, tuple(plan))
        _ATTPLANS[id(adict)] = ent
    return ent[1]


class UBXMessage:
    """UBX Message Class."""

    def __init__(
        self,
        ubxClass: str | int | bytes,
        ubxID: str | int | bytes,
        msgmode: Literal[0, 1, 2],
        parsebitfield: Literal[0, 1, 2] = 1,
        **kwargs,
    ):
        """Constructor.

        If no keyword parms are passed, the payload is taken to be empty.

        If 'payload' is passed as a keyword parm, this is taken to contain the complete
        payload as a sequence of bytes; any other keyword parms are ignored.

        Otherwise, any named attributes will be assigned the value given, all others will
        be assigned a nominal value according to type.

        :param str | int | bytes msgClass: message class as str, int or byte
        :param str | int | bytes msgID: message ID as str, int or byte
        :param Literal[0,1,2] msgmode: message mode (0=GET, 1=SET, 2=POLL)
        :param Literal[0,1,2] parsebitfield: 0 = parse bitfield as bytes, 1 = parse as \
            individual bits, 2 = parse as bytes and bits (1)
        :param kwargs: optional payload keyword arguments
        :raises: UBXMessageError
        """

        # object is mutable during initialisation only
        super().__setattr__("_immutable", False)
        self._mode = msgmode
        self._payload = b""
        self._length = b""
        self._checksum = b""
        self._offset = 0
        self._index = []
        self._sfx = ""  # cached group index suffix e.g. "_03" or "_03_01"
        self._parsebf = parsebitfield

        if msgmode not in (GET, SET, POLL):
            raise UBXMessageError(f"Invalid msgmode {msgmode} - must be 0, 1 or 2")

        # accommodate different formats of msgClass and msgID
        if isinstance(ubxClass, str) and isinstance(
            ubxID, str
        ):  # string e.g. 'CFG', 'CFG-PRT'
            self._ubxClass, self._ubxID = msgstr2bytes(ubxClass, ubxID)
        elif isinstance(ubxClass, int) and isinstance(ubxID, int):  # int e.g. 6, 1
            self._ubxClass, self._ubxID = msgclass2bytes(ubxClass, ubxID)
        elif isinstance(ubxClass, bytes) and isinstance(
            ubxID, bytes
        ):  # bytes e.g. b'\x06', b'\x01'
            self._ubxClass = ubxClass
            self._ubxID = ubxID

        self._do_attributes(**kwargs)

        self._immutable = True  # once initialised, object is immutable

    def _do_attributes(self, **kwargs):
        """
        Populate UBXMessage from named attribute keywords.
        Where a named attribute is absent, set to a nominal value (zeros or blanks).

        :param kwargs: optional payload key/value pairs
        :raises: UBXTypeError
        """

        anam = None

        try:
            if len(kwargs) == 0:  # if no kwargs, assume null payload
                self._payload = b""
            else:
                self._payload = kwargs.get("payload", b"")
                pdict = self._get_dict(**kwargs)  # get appropriate payload dict
                if "payload" in kwargs:  # streaming - fast path
                    self._set_attributes_stream(pdict, kwargs)
                else:
                    for anam, adef in pdict.items():  # process each attribute in dict
                        self._set_attribute(anam, adef, **kwargs)
            self._do_len_checksum()

        except (
            AttributeError,
            struct.error,
            TypeError,
            ValueError,
        ) as err:
            anam = self.__dict__.get("_anam", anam)  # top-level attribute at fault
            raise UBXTypeError(
                (
                    f"Incorrect type for attribute '{anam}' "
                    f"in {['GET', 'SET', 'POLL'][self._mode]} message "
                    f"class {self.identity}"
                )
            ) from err
        except (OverflowError,) as err:
            anam = self.__dict__.get("_anam", anam)  # top-level attribute at fault
            raise UBXTypeError(
                (
                    f"Overflow error for attribute '{anam}' "
                    f"in {['GET', 'SET', 'POLL'][self._mode]} message "
                    f"class {self.identity}"
                )
            ) from err

    def _set_attributes_stream(self, adict: dict, kwargs: dict):
        """
        Parse each attribute in a payload (or group) definition from the payload
        bytes. Equivalent to calling _set_attribute() for each attribute, but
        fixed-size integers and bitfields are decoded inline from a cached plan.

        :param dict adict: payload or group definition
        :param dict kwargs: payload keyword arguments (must include 'payload')
        """

        d = self.__dict__
        payload = self._payload
        sfx = self._sfx
        parsebf = self._parsebf
        anam = None
        try:
            for kind, anam, adef, p1, p2, p3 in _attplan(adict):
                if kind == _K_INT:  # fixed size integer, optionally scaled
                    off = d["_offset"]
                    val = int.from_bytes(payload[off : off + p1], "little", signed=p2)
                    d[anam + sfx] = val if p3 == 1 else round(val * p3, SCALROUND)
                    d["_offset"] = off + p1
                elif kind == _K_FLT:  # IEEE 754 float, optionally scaled
                    off = d["_offset"]
                    val = p2(payload[off : off + p1])[0]
                    d[anam + sfx] = val if p3 == 1 else round(val * p3, SCALROUND)
                    d["_offset"] = off + p1
                elif kind == _K_RAW:  # raw bytes (types X, C)
                    off = d["_offset"]
                    d[anam + sfx] = payload[off : off + p1]
                    d["_offset"] = off + p1
                elif kind == _K_BIT and parsebf == 1:  # bitfield parsed as bits
                    off = d["_offset"]
                    bitfield = int.from_bytes(payload[off : off + p1], "little")
                    shift = 0
                    for key, atts, mask, ares, store in p2:
                        if store:
                            val = (bitfield >> shift) & mask
                            d[key + sfx] = (
                                val if ares == 1 else round(val * ares, SCALROUND)
                            )
                        shift += atts
                    d["_offset"] = off + p1
                else:
                    self._set_attribute(anam, adef, **kwargs)
        except Exception:
            # record top-level attribute at fault for error reporting
            # (outermost group wins as the exception propagates upward)
            d["_anam"] = anam
            raise

    def _set_attribute(self, anam: str, adef: str | tuple[str, dict], **kwargs):
        """
        Recursive routine to set individual or grouped payload attributes.

        :param str anam: attribute name
        :param str | tuple[str, dict] adef: attribute definition
        :param kwargs: optional payload key/value pairs
        """

        anamsfx = anam[-4:]
        if anamsfx == BITFIELD:  # 'X' type bitfield
            sdef, _ = adef
            if self._parsebf in (1, 2):  # if we're parsing bitfields
                if self._parsebf == 2:  # parse as bits and single attribute
                    self._set_attribute_single(anam[0:-4], sdef, offset=False, **kwargs)
                self._set_attribute_bitfield(adef, **kwargs)
            else:  # parse as single attribute only
                self._set_attribute_single(anam[0:-4], sdef, **kwargs)
        elif anamsfx == GROUP:  # repeating group
            self._set_attribute_group(adef, **kwargs)
        else:  # single attribute
            self._set_attribute_single(anam, adef, **kwargs)

    def _set_attribute_group(self, adef: tuple[str | int, dict], **kwargs):
        """
        Process (nested) group of attributes.

        :param tuple[str, dict] adef: attribute definition - tuple of (num repeats, attribute dict)
        :param kwargs: optional payload key/value pairs
        """

        self._index.append(0)  # add a (nested) group index
        anam, gdict = adef  # attribute signifying group size, group dictionary
        # if CFG-VALGET or CFG-VALSET message, use dedicated method to
        # parse as configuration key value pairs
        if self._ubxClass == b"\x06" and (
            (self._ubxID == b"\x8b" and self._mode == GET)
            or (self._ubxID == b"\x8a" and self._mode == SET)
        ):
            self._set_attribute_cfgval(self._offset, **kwargs)
        else:
            # derive or retrieve number of items in group
            if isinstance(anam, int):  # fixed number of repeats
                gsiz = anam
            elif anam == VARIABLE:  # number of repeats 'variable by size'
                gsiz = self._calc_num_repeats(gdict, self._payload, self._offset, 0)
            else:  # number of repeats is defined in named attribute
                gsiz = getattr(self, anam)
                # special handling for ESF-MEAS message types
                if (
                    self._ubxClass == b"\x10"
                    and self._ubxID == b"\x02"
                    and self._mode == SET
                ):
                    if getattr(self, "calibTtagValid", 0):
                        gsiz += 1
            # recursively process each group attribute,
            # incrementing the payload offset and index as we go
            for i in range(gsiz):
                self._index[-1] = i + 1
                self._update_sfx()
                if "payload" in kwargs:
                    self._set_attributes_stream(gdict, kwargs)
                else:
                    for anam1, adef1 in gdict.items():
                        self._set_attribute(anam1, adef1, **kwargs)

        self._index.pop()  # remove this (nested) group index
        self._update_sfx()

    def _update_sfx(self):
        """
        Refresh cached attribute name suffix from the current (nested)
        group index, so it is built once per group iteration rather
        than once per attribute.
        """

        self.__dict__["_sfx"] = "".join([f"_{i:02d}" for i in self._index if i > 0])

    def _set_attribute_single(
        self,
        anam: str,
        adef: str | tuple[str, float],
        offset: bool = True,
        **kwargs,
    ):
        """
        Set individual attribute value, applying scaling where appropriate.

        :param str anam: attribute keyword
        :param str | tuple[str, float] adef: attribute definition
        :param bool offset: update payload offset Y/N (needed for parsebitfield=2)
        :param kwargs: optional payload key/value pairs
        """
        # pylint: disable=no-member

        # if attribute is scaled
        ares = 1
        if isinstance(adef, tuple):
            ares = adef[1]  # attribute resolution (i.e. scaling factor)
            adef = adef[0]  # attribute definition

        # if attribute is part of a (nested) repeating group, suffix name with index
        sfx = self._sfx
        anami = anam + sfx if sfx else anam

        # determine attribute size (bytes)
        if adef == CH:  # variable length string
            asiz = len(self._payload)
        elif adef == PMPLEN:  # variable length integer
            asiz = self.numBytesUserData
            adef = f"U{asiz:03}"
        else:
            asiz = ATTMETA[adef][1]

        # if payload keyword has been provided,
        # use the appropriate offset of the payload
        if "payload" in kwargs:
            valb = self._payload[self._offset : self._offset + asiz]
            if ares == 1:
                val = bytes2val(valb, adef)
            else:
                val = round(bytes2val(valb, adef) * ares, SCALROUND)
        else:
            # if individual keyword has been provided,
            # set to provided value, else set to
            # nominal value
            val = kwargs.get(anami, nomval(adef))
            if ares == 1:
                valb = val2bytes(val, adef)
            else:
                valb = val2bytes(int(val / ares), adef)
            self._payload += valb

        if anami[0:3] == "_HP":  # high precision component of earlier attribute
            # add standard and high precision values in a single attribute
            # setattr(self, anami[3:], round(getattr(self, anami[3:]) + val, SCALROUND))
            self.__dict__[anami[3:]] = round(getattr(self, anami[3:]) + val, SCALROUND)
        else:
            # setattr(self, anami, val)
            self.__dict__[anami] = val

        if offset:
            # direct write avoids the (slow) immutability __setattr__ override
            self.__dict__["_offset"] = self._offset + asiz

    def _set_attribute_bitfield(self, atyp: tuple[str, dict], **kwargs):
        """
        Parse bitfield attribute (type 'X').

        :param tuple[str,dict] atyp: attribute type e.g. ('X002': {...})
        :param kwargs: optional payload key/value pairs
        """
        # pylint: disable=no-member

        btyp, bdict = atyp  # type of bitfield, bitfield dictionary
        bsiz = ATTMETA[btyp][1]  # size of bitfield in bytes

        if "payload" in kwargs:  # streaming: use pre-computed bitfield layout
            bitfield = int.from_bytes(
                self._payload[self._offset : self._offset + bsiz], "little"
            )
            d = self.__dict__
            sfx = self._sfx
            shift = 0
            for key, atts, mask, ares, store in _bitplan(bdict):
                if store:
                    val = (bitfield >> shift) & mask
                    d[key + sfx] = val if ares == 1 else round(val * ares, SCALROUND)
                shift += atts
            d["_offset"] = self._offset + bsiz
            return

        bfoffset = 0

        # if payload keyword has been provided,
        # use the appropriate offset of the payload
        if "payload" in kwargs:
            bitfield = int.from_bytes(
                self._payload[self._offset : self._offset + bsiz], "little"
            )
        else:
            bitfield = 0

        # process each flag in bitfield
        for key, keyt in bdict.items():
            bitfield, bfoffset = self._set_attribute_bits(
                bitfield, bfoffset, key, keyt, **kwargs
            )

        # update payload
        if "payload" not in kwargs:
            self._payload += bitfield.to_bytes(bsiz, "little")

        self._offset += bsiz

    def _set_attribute_bits(
        self,
        bitfield: int,
        bfoffset: int,
        key: str,
        keyt: str | tuple[str, float],
        **kwargs,
    ) -> tuple[int, int]:
        """
        Set individual bit flag from bitfield.

        :param int bitfield: bitfield
        :param int bfoffset: bitfield offset in bits
        :param str key: attribute key name
        :param str | tuple[str,float] keyt: key type e.g. 'U001'
        :param kwargs: optional payload key/value pairs
        :return: (bitfield, bfoffset)
        :rtype: tuple[int,int]
        """
        # pylint: disable=no-member

        # if attribute is part of a (nested) repeating group, suffix name with index
        keyr = key
        for i in self._index:  # one index for each nested level
            if i > 0:
                keyr += f"_{i:02d}"

        # if attribute is scaled
        ares = 1
        if isinstance(keyt, tuple):
            ares = keyt[1]  # attribute resolution (i.e. scaling factor)
            keyt = keyt[0]  # attribute definition

        atts = attsiz(keyt)  # determine flag size in bits

        if "payload" in kwargs:
            val = (bitfield >> bfoffset) & ((1 << atts) - 1)
            if ares != 1:
                val = round(val * ares, SCALROUND)
        else:
            val = kwargs.get(keyr, 0)
            val2 = val
            if ares != 1:
                val2 = int(val2 / ares)
            bitfield = bitfield | (val2 << bfoffset)

        if key[0:8] != "reserved":  # don't bother to set reserved bits
            # setattr(self, keyr, val)
            self.__dict__[keyr] = val
        return (bitfield, bfoffset + atts)

    def _set_attribute_cfgval(self, offset: int, **kwargs):
        """
        Parse CFG-VALGET / CFG-VALSET payload to set of configuration
        key value pairs.

        :param int offset: payload offset
        :param **kwargs:  optional payload key/value pairs
        :raises: UBXMessageError

        """

        KEYLEN = 4
        if "payload" in kwargs:
            self._payload = kwargs["payload"]
        else:
            raise UBXMessageError(
                "CFG-VALGET message definitions must include payload keyword"
            )
        cfglen = len(self._payload[offset:])

        i = 0
        while offset < cfglen:
            if i == KEYLEN:
                key = int.from_bytes(
                    self._payload[offset : offset + KEYLEN], "little", signed=False
                )
                keyname, att = cfgkey2name(key)
                atts = attsiz(att)
                valb = self._payload[offset + KEYLEN : offset + KEYLEN + atts]
                val = bytes2val(valb, att)
                # setattr(self, keyname, val)
                self.__dict__[keyname] = val
                i = 0
                offset += KEYLEN + atts

            else:
                i += 1

    def _do_len_checksum(self):
        """
        Calculate and format payload length and checksum as bytes.
        """

        self._length = val2bytes(len(self._payload), U2)
        self._checksum = calc_checksum(
            self._ubxClass + self._ubxID + self._length + self._payload
        )

    def _get_dict(self, **kwargs) -> dict:
        """
        Get payload dictionary corresponding to message mode (GET/SET/POLL)
        Certain message types need special handling as alternate payload
        variants exist for the same ubxClass/ubxID/mode.

        :param kwargs: optional payload key/value pairs
        :return: dictionary representing payload definition
        :rtype: dict

        """

        try:
            msg = self._ubxClass + self._ubxID
            variant = VARIANTS[self._mode].get(msg, False)
            if variant and msg[0] == 0x13:  # MGA
                pdict = variant(msg, self._mode, **kwargs)
            elif variant:
                pdict = variant(**kwargs)
            elif self._mode == POLL:
                pdict = UBX_PAYLOADS_POLL[self.identity]
            elif self._mode == SET:
                pdict = UBX_PAYLOADS_SET[self.identity]
            else:
                # Unknown GET message, parsed to nominal definition
                if self.identity[-7:] == "NOMINAL":
                    pdict = {}
                else:
                    pdict = UBX_PAYLOADS_GET[self.identity]
            return pdict
        except KeyError as err:
            mode = ["GET", "SET", "POLL"][self._mode]
            raise UBXMessageError(
                f"Unknown message type {escapeall(self._ubxClass + self._ubxID)}, mode {mode}. "
                "Check 'msgmode' setting is appropriate for data stream"
            ) from err

    def _calc_num_repeats(
        self, attd: dict, payload: bytes, offset: int, offsetend: int = 0
    ) -> int:
        """
        Deduce number of items in 'variable by size' repeating group by
        dividing length of remaining payload by length of group.

        This is predicated on there being only one such repeating group
        per message payload, which is true for all currently supported types.

        :param dict attd: grouped attribute dictionary
        :param bytes payload : raw payload
        :param int offset: number of bytes in payload before repeating group
        :param int offsetend: number of bytes in payload after repeating group
        :return: number of repeats
        :rtype: int

        """

        lenpayload = len(payload) - offset - offsetend
        lengroup = 0
        for _, val in attd.items():
            if isinstance(val, tuple):
                val, _ = val
            lengroup += attsiz(val)
        return int(lenpayload / lengroup)

    def __str__(self) -> str:
        """
        Human readable representation.

        :return: human readable representation
        :rtype: str

        """

        clsid = None
        msgid = None

        umsg_name = self.identity
        if self._payload == b"":
            return f"<UBX({umsg_name})>"
        if self.identity[-7:] == "NOMINAL":
            return f"<UBX({umsg_name}, payload={escapeall(self._payload)})>"

        stg = f"<UBX({umsg_name}, "
        for i, att in enumerate(self.__dict__):
            if att[0] != "_":  # only show public attributes
                val = self.__dict__[att]
                # escape all byte chars
                if (
                    isinstance(val, bytes)
                    and att not in ("datumName",)
                    and self.identity != "MON-VER"
                ):
                    val = escapeall(val)
                if att[0:6] == "gnssId":  # attribute is a GNSS ID
                    val = gnss2str(val)  # get string representation e.g. 'GPS'
                if att[0:5] == "sigId":  # attribute is a Signal ID
                    idx = att.split("_", 1)  # check for group index
                    idxs = f"_{idx[1]}" if len(idx) > 1 else ""
                    if hasattr(self, f"gnssId{idxs}"):
                        # get string representation e.g. 'L1_C/A'
                        val = sigid2str(getattr(self, f"gnssId{idxs}"), val)
                if att == "iTOW":  # attribute is a GPS Time of Week
                    val = itow2utc(val)  # show time in UTC format
                # if it's an ACK, we show what it's acknowledging in plain text
                # if it's a CFG-MSG, we show what message class/id it refers to in plain text
                if self._ubxClass == b"\x05" or (
                    self._ubxClass == b"\x06" and self._ubxID == b"\x01"
                ):
                    if att in ["clsID", "msgClass"]:
                        clsid = val2bytes(val, U1)
                        val = UBX_CLASSES.get(clsid, clsid)
                    if att == "msgID" and clsid:
                        msgid = val2bytes(val, U1)
                        val = UBX_MSGIDS.get(clsid + msgid, clsid + msgid)
                stg += att + "=" + str(val)
                if i < len(self.__dict__) - 1:
                    stg += ", "
        stg += ")>"

        return stg

    def __repr__(self) -> str:
        """
        Machine readable representation.

        eval(repr(obj)) = obj

        :return: machine readable representation
        :rtype: str

        """

        if self._payload == b"":
            return f"UBXMessage({self._ubxClass}, {self._ubxID}, {self._mode})"
        return f"UBXMessage({self._ubxClass}, {self._ubxID}, {self._mode}, payload={self._payload})"

    def __setattr__(self, name, value):
        """
        Override setattr to make object immutable after instantiation.

        :param str name: attribute name
        :param object value: attribute value
        :raises: UBXMessageError

        """

        if self._immutable:
            raise UBXMessageError(
                f"Object is immutable. Updates to {name} not permitted after initialisation."
            )

        super().__setattr__(name, value)

    def serialize(self) -> bytes:
        """
        Serialize message.

        :return: serialized output
        :rtype: bytes

        """

        return (
            UBX_HDR
            + self._ubxClass
            + self._ubxID
            + self._length
            + (b"" if self._payload is None else self._payload)
            + self._checksum
        )

    @property
    def identity(self) -> str:
        """
        Returns message identity in plain text form.

        If the message is unrecognised, the message is parsed
        to a nominal payload definition UBX-NOMINAL and
        the term 'NOMINAL' is appended to the identity.

        :return: message identity e.g. 'CFG-MSG'
        :rtype: str

        """

        try:
            # all MGA messages except MGA-DBD need to be identified by the
            # 'type' attribute - the first byte of the payload
            if self._ubxClass == b"\x13" and self._ubxID != b"\x80" and (self._payload):
                umsg_name = UBX_MSGIDS[
                    self._ubxClass + self._ubxID + self._payload[0:1]
                ]
            else:
                umsg_name = UBX_MSGIDS[self._ubxClass + self._ubxID]
        except KeyError:
            # unrecognised u-blox message, parsed to UBX-NOMINAL definition
            if self._ubxClass in UBX_CLASSES:  # known class
                cls = UBX_CLASSES[self._ubxClass]
            else:  # unknown class
                cls = "UNKNOWN"
            umsg_name = (
                f"{cls}-{int.from_bytes(self._ubxClass, 'little'):02x}"
                + f"{int.from_bytes(self._ubxID, 'little'):02x}-NOMINAL"
            )
        return umsg_name

    @property
    def msg_cls(self) -> bytes:
        """
        Class id getter.

        :return: message class as bytes
        :rtype: bytes

        """
        return self._ubxClass

    @property
    def msg_id(self) -> bytes:
        """
        Message id getter.

        :return: message id as bytes
        :rtype: bytes

        """

        return self._ubxID

    @property
    def length(self) -> int:
        """
        Payload length getter.

        :return: payload length as integer
        :rtype: int

        """

        return bytes2val(self._length, U2)

    @property
    def payload(self) -> bytes:
        """
        Payload getter - returns the raw payload bytes.

        :return: raw payload as bytes
        :rtype: bytes

        """

        return self._payload

    @property
    def msgmode(self) -> int:
        """
        Message mode getter.

        :return: msgmode as integer
        :rtype: int

        """

        return self._mode

    @staticmethod
    def config_set(
        layers: int, transaction: int, cfgData: list[tuple[int | str, object]]
    ) -> "UBXMessage":  # PEP 484 forward references
        """
        Construct CFG-VALSET message from an array of
        configuration database (key, value) tuples. Keys
        can be in int (keyID) or str (keyname) format.

        :param int layers: memory layer(s) SET_LAYER_RAM (1) = RAM,
            SET_LAYER_BBR (2) = Battery Backed RAM, SETLAYER_FLASH (4) = Flash
        :param int transaction: TXN_NONE (0) = no txn, TXN _START (1) = start txn,
            TXN_ONGOING (2) = continue txn, TXT_COMMIT (3) = apply txn
        :param list[tuple[int| str,object]] cfgData: list of up to 64 tuples (key, value)
        :return: UBXMessage CFG-VALSET
        :rtype: UBXMessage
        :raises: UBXMessageError

        """

        num = len(cfgData)
        if num > 64:
            raise UBXMessageError(
                f"Number of configuration tuples {num} exceeds maximum of 64"
            )

        version = val2bytes(0 if transaction == 0 else 1, U1)
        layersb = val2bytes(layers, U1)
        transactionb = val2bytes(transaction, U1)
        payload = version + layersb + transactionb + b"\x00"
        lis = b""

        for cfgItem in cfgData:
            att = ""
            key, val = cfgItem
            if isinstance(key, str):  # if key is a string (keyname)
                kid, att = cfgname2key(key)  # lookup keyID & attribute type
            else:
                kid = key
                key, att = cfgkey2name(key)  # lookup attribute type
            keyb = val2bytes(kid, U4)
            valb = val2bytes(val, att)
            lis = lis + keyb + valb

        return UBXMessage("CFG", "CFG-VALSET", SET, payload=payload + lis)

    @staticmethod
    def config_del(
        layers: int, transaction: int, keys: list[int | str]
    ) -> "UBXMessage":  # PEP 484 forward references
        """
        Construct CFG-VALDEL message from an array of
        configuration database keys. Keys can be in int (keyID)
        or str (keyname) format.

        :param int layers: non-volatile memory layer(s) SET_LAYER_BBR (2) = Battery Backed RAM,
            SET_LAYER_FLASH (4) = Flash
        :param int transaction: TXN_NONE (0) = no txn, TXN _START (1) = start txn,
            TXN_ONGOING (2) = continue txn, TXT_COMMIT (3) = apply txn
        :param list[int | str] keys: array of up to 64 keys as int (keyID) or string (keyname)
        :return: UBXMessage CFG-VALDEL
        :rtype: UBXMessage
        :raises: UBXMessageError

        """

        num = len(keys)
        if num > 64:
            raise UBXMessageError(
                f"Number of configuration keys {num} exceeds maximum of 64"
            )

        version = val2bytes(0 if transaction == 0 else 1, U1)
        layersb = val2bytes(layers, U1)
        transactionb = val2bytes(transaction, U1)
        payload = version + layersb + transactionb + b"\x00"
        lis = b""

        for key in keys:
            if isinstance(key, str):  # if keyname as a string
                key, _ = cfgname2key(key)  # lookup keyID
            keyb = val2bytes(key, U4)
            lis = lis + keyb

        return UBXMessage("CFG", "CFG-VALDEL", SET, payload=payload + lis)

    @staticmethod
    def config_poll(
        layer: int, position: int, keys: list[int | str]
    ) -> "UBXMessage":  # PEP 484 forward references
        """
        Construct CFG-VALGET message from an array of
        configuration database keys, which can be in int (keyID)
        or str (keyname) format.

        :param int layer: memory layer POLL_LAYER_RAM (0) = RAM,
            POLL_LAYER_BBR (1) = Battery-backed RAM, POLL_LAYER_FLASH (2) = Flash,
            POLL_LAYER_DEFAULT (7) = Default
        :param int position: number of keys to skip before returning result
        :param list[int | str] keys: array of up to 64 keys as int (keyID) or str (keyname)
        :return: UBXMessage CFG-VALGET
        :rtype: UBXMessage
        :raises: UBXMessageError

        """

        num = len(keys)
        if num > 64:
            raise UBXMessageError(
                f"Number of configuration keys {num} exceeds maximum of 64"
            )

        version = val2bytes(0, U1)
        layerb = val2bytes(layer, U1)
        positionb = val2bytes(position, U2)
        payload = version + layerb + positionb
        lis = b""

        for key in keys:
            if isinstance(key, str):  # if keyname as a string
                key, _ = cfgname2key(key)  # lookup keyID
            keyb = val2bytes(key, U4)
            lis = lis + keyb

        return UBXMessage("CFG", "CFG-VALGET", POLL, payload=payload + lis)
