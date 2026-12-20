# pyubx2 Release Notes

### RELEASE 1.4.3

1. Various internal performance enhancements without major refactoring - approx 67% improvement in stream parse throughput.
   
   **Note:** No change in API but internal format of UBX payload definition dictionaries amended; type and size is now tuple `(U, 24)` rather than sliced string `"U024"`. **This may impact any script that references the old internal `ubxtypes_core.py` type constants** (this includes PyGPSClient).
1. Add reverse dict for faster `UBX_CONFIG_DATABASE` integer key lookups (100x faster).
1. Improved validation in `val2signmag` and `val2twoscomp` helper methods.

### RELEASE 1.4.2

1. Add new configuration database keys and message definitions for X20P firmware HPG 2.12:

   - "CFG_MSGOUT_PUBX_ID_SVSTATUS2_I2C": (0x209106f2,U1),
   - "CFG_MSGOUT_PUBX_ID_SVSTATUS2_SPI": (0x209106f6,U1),
   - "CFG_MSGOUT_PUBX_ID_SVSTATUS2_UART1": (0x209106f3,U1),
   - "CFG_MSGOUT_PUBX_ID_SVSTATUS2_UART2": (0x209106f4,U1),
   - "CFG_MSGOUT_PUBX_ID_SVSTATUS2_USB": (0x209106f5,U1),
   - "CFG_MSGOUT_UBX_NAV_SBASX_I2C": (0x209106ed,U1),
   - "CFG_MSGOUT_UBX_NAV_SBASX_SPI": (0x209106f1,U1),
   - "CFG_MSGOUT_UBX_NAV_SBASX_UART1": (0x209106ee,U1),
   - "CFG_MSGOUT_UBX_NAV_SBASX_UART2": (0x209106ef,U1),
   - "CFG_MSGOUT_UBX_NAV_SBASX_USB": (0x209106f0,U1),

1. Update minimum versions of pynmeagps and pyrtcm (incorporates some bug fixes).

### RELEASE 1.4.1

1. Cater for alternative MON-RF payload definition e.g. F9R HPS 1.30 (20-byte repeating group rather than 24-byte). Fixes #216
1. Remove Python 3.10 from build and test workflows (now End of Life). pyubx2 will continue to work under 3.10 until otherwise advised.

### RELEASE 1.4.0

1. Add support for [GAL OSNMA configuration messages MGA-GAL-OSNMA-MERKLE and MGA-GAL-OSNMA-PUBKEY](
   https://content.u-blox.com/sites/default/files/documents/OSNMA_configuration_using_u-center_AppNote_UBXDOC-963802114-12194.pdf) (Open Service Navigation Message Authentication)
1. RXM-PMP (Point to Multipoint) payload definition simplified. Rather than a repeating group of single integers, the userData field is now rendered as a single long integer representing a segment of the incoming datastream (e.g. PointPerfect L-Band or MQTT datastream). To reconstruct the segment as bytes, use:
   ```python
   if hasattr(parsed, "numBytesUserData"): # V1
      datalen = parsed.numBytesUserData
   else:
      datalen = 504 #V0
   userBytes = int.to_bytes(parsed.userData, datalen, "little")
   ```

### RELEASE 1.3.9

1. Interval refactoring to accommodate scaling of individual bitfield attributes.
1. Update docstrings and type hints.
1. No functional changes.

### RELEASE 1.3.8

1. 46 new F11-M11 SPG 7 configuration database items (mainly CFG-GEOFENCE parameters)
1. Minor internal code enhancements (pylint advisories) in ubxreader.py
1. Python 3.15.0-rc.2 added to build and test workflows.

### RELEASE 1.3.7

1. Add support for ZED-X20 firmware HPG 2.11 
   - https://www.u-blox.com/sites/default/files/documents/u-blox-X20-HPG-2.11_InterfaceDescription_UBXDOC-304424225-21617.pdf
   - https://www.u-blox.com/sites/default/files/documents/HPG211_RN_UBXDOC-304424225-21629.pdf
   - new message type MON-PMP (monitor L-band point-to-multipoint carrier/noise i.e. SPARTN UBX-RXM-PMP)
   - new configuration database items:
     - "CFG_MSGOUT_UBX_MON_PMP_I2C": (0x20910322, U1),
	  - "CFG_MSGOUT_UBX_MON_PMP_SPI": (0x20910326, U1),
	  - "CFG_MSGOUT_UBX_MON_PMP_UART1": (0x20910323, U1),
	  - "CFG_MSGOUT_UBX_MON_PMP_UART2": (0x20910324, U1),
	  - "CFG_MSGOUT_UBX_MON_PMP_USB": (0x20910325, U1),
	  - "CFG_RTCM_MSM_OUT_RANGERATE_SIGN": (0x10090011, L),
	  - "CFG_SIGNAL_LBAND_ENA": (0x1031002a, L),
	  - "CFG_SIGNAL_LBAND_PMP_ENA": (0x1031002f, L),
   - **NB**: CFG-NAVCOR-ENABLE_HOST removed (Host-provided corrections are now always enabled)
   - **NB**: Galileo HAS and OSNMA cannot be enabled at the same time

### RELEASE 1.3.6

1. Add `msgfilter` argument to UBXReader to allow user to filter output by one or more message identities. If set, only filtered raw messages will be parsed (e.g. UBX `0x0107` *(must be integer)*, NMEA `"GNGSA"` or RTCM `1077`); the remainder will be `None`. Default is "" (no filter). If you're only interested in specific messages, this can significantly improve parsing speed for a given datastream.

    ```
    from pyubx2 import UBXReader

    with open("ubxdata.log",'rb') as stream:
       ubr = UBXReader(stream, msgfilter=(0x0107,0x0104)) # NAV-PVT, NAV-DOP
       for raw, parsed in ubr:
          if parsed is not None:
             print(parsed)
    ```
    ```
    <UBX(NAV-DOP, iTOW=16:31:54, gDOP=1.17, pDOP=1.04, tDOP=0.54, vDOP=0.89, hDOP=0.53, nDOP=0.39, eDOP=0.36)>
    <UBX(NAV-PVT, iTOW=16:31:55, year=2024, month=8, day=23, hour=16, min
    ...
    ```
1. Enhance `parsing` argument to UBXReader - permissible values:
   - `PARSE_NONE` (0) - No message parsing, raw output only. Parsed data is `None`.
   - `PARSE_FULL` (1) - Full parsing of all message attributes (the default). Parsed data is a `UBXMessage`, `NMEAMessage` or `RTCMMessage` object.
   - `PARSE_META` (2) - Parse only basic metadata from messages (protocol, identity and length). Parsed data is a formatted `str` object. Significantly faster than full parsing, but individual data attributes will no longer be available.

    ```
    from pyubx2 import UBXReader, PARSE_META

    with open("ubxdata.log",'rb') as stream:
       ubr = UBXReader(stream, parsing=PARSE_META)
       for raw, parsed in ubr:
          if parsed is not None:
             print(parsed)
    ```
    ```
    <UBX(0x0107, length=100, data=b'\xb5b\x01\x07\\\x00(\ ... )>
    <RTCM(1042, length=70, data=b'\xd3\x00@A(\x87\x98\x1e ... )>
    ...
    ```

**FYI** See also [pygnssutils.GNSSReader](https://github.com/semuconsulting/pygnssutils#gnssreader), which offers similar functionality to UBXReader but for a wider range of GNSS protocols, and outputs a generic `GNSSMessage` object (*rather than a `str` object*) when `parsing=PARSE_META`.

### RELEASE 1.3.5

1. Update NAV-DAHEADING v2 message definition for production firmware HDG 2.00 Interface Specification.

### RELEASE 1.3.4

1. Minor performance improvements to parsing.
1. Update support for ZED-X20D (https://content.u-blox.com/sites/default/files/documents/ZED-X20D_HDG200_RN_UBXDOC-304424225-21402.pdf):

### RELEASE 1.3.3

1. Add new configuration database keys for ZED-X20P:

### RELEASE 1.3.2

1. Add support for undocumented UBX `NAV-DAHEADING` (0x01 0x45) message type.

### RELEASE 1.3.1

1. Fix spurious type validation in 'X' CFG-VALGET attributes - Fixes #204.

### RELEASE 1.3.0

1. Add support for UBX MGA advanced calibration support commands and polls (MGA-SF-INI, MGA-SF-INI2, MGA-INI-ATT, MGA-SF) - thanks to @ariansharifi for contribution.

### RELEASE 1.2.60

1. Update minumum pynmeagps version to 1.1.2.
1. Add UBXReader `encoding` argument for chunked encoded socket streams.
1. Add a third value '2' to UBXReader and UBXMessage `parsebitfield` argument (*previously a simple boolean*); 0 = parse bitfield as bytes, 1 = parse bitfield as individual bits, 2 = parse bitfield as *both* bytes *and* bits (1)

### RELEASE 1.2.59

1. Add additional E6/L6 SIGID decodes.
1. Update `str()` method to decode sigId where possible e.g. `L1_C/A`, `E1_C`. 
1. Minor updates to static configuration database methods `config_set`, `config_get` & `config_del` to tolerate hyphens in configuration database key names e.g. “CFG-MSGOUT-UBX_RXM_RAWX_UART1” is treated as "CFG_MSGOUT_UBX_RXM_RAWX_UART1".

### RELEASE 1.2.58

1. Minimum pynmeagps version updated to 1.0.54 - incorporates additional support for proprietary Quectel NMEA sentences.
1. Minor updates to `itow2utc()` helper methods to add leapsecond offset parameter (defaults to 18, valid from 2017).

### RELEASE 1.2.57

ENHANCEMENTS:

1. NAV Payload definition updates for ZED-X20P HPG 2.00 (NAV-GEOFENCE, NAV-PVT, NAV-SAT, NAV-SIG, NAV-TIMETRUSTED).
1. Add new configuration database keys and other minor updates for ZED-F9R HPS 1.40 - thanks to @djshake for contribution.

### RELEASE 1.2.56

ENHANCEMENTS:

1. Add support for CFG-OTP (set one-time programmable memory) message.

FIXES:

1. Remove duplicate CFG-SIGNAL keys from UBX_CONFIG_DATABASE

### RELEASE 1.2.55

FIXES:

1. Correction to SEC-SIG v2 payload definition - Fixes #186.

### RELEASE 1.2.54

FIXES:

1. Fix SEC-SIG v2 payload definition (repeating group omitted) - Fixes #186.

CHANGES:

1. Minor changes to `dop2str()` helper method.
1. Minimum pyrtcm version updated to 1.1.8 (includes some exception handling enhancements).

### RELEASE 1.2.53

CHANGES:

1. New ZED-X20P configuration database keys added.
1. Update minimum pyrtcm version to 1.1.7.

### RELEASE 1.2.52

CHANGES:

1. Inherit SocketWrapper from pynmeagps.
1. Update minimum pynmeagps version to 1.0.50 (adds GPFMI support).
1. Add status decodes for ESF-ALG.

### RELEASE 1.2.51

CHANGES:

1. Update minimum versions of pynmeagps (1.0.49) and pyrtcm (1.1.5) to ensure latest fixes and enhancements are included in NMEA and RTCM3 processing.
1. No other functional changes to UBX processing.

### RELEASE 1.2.50

FIXES:

1. Fix typos in AID-ALPSRV message definitions - thanks to @wheirman for contribution.
1. Add alternate AID-ALPSRV Request and Send GET message types.

ENHANCEMENTS:

1. Minor internal streamlining of helper methods.

### RELEASE 1.2.49

ENHANCEMENTS:

1. Enhance val2bytes() helper method exception handling - addresses #173.

### RELEASE 1.2.48

ENHANCEMENTS:

1. Add helper methods `val2twoscomp` and `val2signmag` to convert signed integer to appropriate two's complement or sign magnitude binary representation.

### RELEASE 1.2.47

ENHANCEMENTS:

1. Add 37 additional config database keys for F9P HPG 1.50 (FYI UBX NAV-TIMETRUSTED message type 0x0164 added in this firmware version, but definition not yet publicly documented).
1. Drop active support for Python 3.8, which is now End of Life.

### RELEASE 1.2.46

ENHANCEMENTS:

1. Minimum version of pynmeagps updated to 1.0.42 - incorporates additional NMEA sentence definitions and helper functions.

### RELEASE 1.2.45

ENHANCEMENTS:

1. Add SEC-OSNMA payload definition.

FIXES:

1. Fix SEC-SIGLOG payload definition - thanks to @Niederb for contribution.
1. Cater for alternate (v1, v2) versions of SEC-SIG message = Fixes [#156](https://github.com/semuconsulting/pyubx2/issues/156).

### RELEASE 1.2.44

CHANGES:

1. Add `process_monver()` helper method to extract dictionary of hardware, firmware and software version identifiers from parsed MON-VER message.
1. Sphinx documentation and docstrings enhanced to include global constants and decodes.
1. `socket_stream.SocketStream` class renamed to `socket_wrapper.SocketWrapper` class for clarity.

### RELEASE 1.2.43

FIXES:

1. Fix typo in NAV-PVT definition = difSoln is now diffSoln. Fixes [#152](https://github.com/semuconsulting/pyubx2/issues/152). **NB:** any existing references to `msg.difSoln` will need to be changed to `msg.diffSoln` in user code.

### RELEASE 1.2.42

ENHANCEMENTS:

1. Internal refactoring to improve performance and exception handling.

### RELEASE 1.2.41

ENHANCEMENTS:

1. Enhance stream exception handling. Fixes #149

### RELEASE 1.2.40

ENHANCEMENTS:

1. Internal field naming clarified and docstrings updated - no functional changes.

### RELEASE 1.2.39

FIXES:

1. Fix incorrect UBX MGA-GPS-EPH payload definition Fixes [#141](https://github.com/semuconsulting/pyubx2/issues/141)

### RELEASE 1.2.38

CHANGES:

1. Add val2sphp helper method to convert high precision (9dp) coordinate to separate standard and high precision components, as required by some CFG and NAV messages.
1. Add utc2itow helper method to convert utc datetime to GPS week number and time of week.
1. Add getinputmode helper to determinate mode of input UBX message (SET or POLL). Add new UBXReader msgmode of SETPOLL (0x03), which will automatically determine input mode.

### RELEASE 1.2.37

CHANGES:

1. Streamline parsing of NAV messages with high precision attributes (NAV-HPPOSSEC, NAV-HPPOSLLH, NAV-RELPOSNED). High precision attributes will now be prefixed "_HP" in the payload definitions, and their scaled values will be automatically added to the corresponding standard precision attribute. The high precision attribute will be omitted from the parsed message (so, for example, the parsed NAV-RELPOSNED message will no longer include both relPosN and relPosHPN values - relPosN will include the scaled relPosHPN value).
1. Add new configuration database items for F10 SPG 6.0 and F9 L1L5 1.41 firmware:

    "CFG_HW_ANT_ON_SHORT_US": (0x30a3003c, U2),

### RELEASE 1.2.36

CHANGES:

1. Update min pynmeagps and pyrtcm versions.
1. Update pyrtcm streaming test cases.
1. Minor black formatting.
1. Add planar helper method from pynmeagps.

### RELEASE 1.2.35

FIXES:

1. Fix typo in UBX-ESF-INS payload definition Fixes [#133](https://github.com/semuconsulting/pyubx2/issues/133)

### RELEASE 1.2.34

ENHANCEMENTS:

1. Cater for NMEA streams with LF (b"\x0a") rather than CRLF (b"\x0d\x0a") message terminators.
2. Simplify string representation of NOMINAL (undocumented) payload definitions to "<UBX(IDENTITY-NOMINAL, payload="b\x99...")>".

### RELEASE 1.2.33

ENHANCEMENTS: 

1. Add legacy `TpNotLocked` bit flag to TIM-TP definition

### RELEASE 1.2.32

ENHANCEMENTS: 

1. Cater for legacy "BD" (Beidou) NMEA Talker ID.

### RELEASE 1.2.31

ENHANCEMENTS:

1. ESF payload definitions updated for firmware HPS 1.30.

FIXES:

1. Fix thrashing in SocketStream if connection closed.

### RELEASE 1.2.30

ENHANCEMENTS:

1. Added `ubxtypes_decodes.py` containing a series of reference lookup dictionaries for various UBX attributes.

FIXES:

1. Fix MON-RF payload definition [#122](https://github.com/semuconsulting/pyubx2/issues/122). Thanks to @dcrowe for contribution.

### RELEASE 1.2.29

ENHANCEMENTS:

1. Add 'NAVIC' to list of gnssId enumerations - cosmetic only, no functional change.

### RELEASE 1.2.28

ENHANCEMENTS:

1. Add write capability to socket_stream wrapper, allowing clients to write to UBXReader socket stream (`UBXReader.datastream`) as well as read from it.
1. Update constructor arguments and docstrings to clarify API (no functional changes).
1. Min pynmeagps and pyrtcm version dependency updated to 1.0.27 and 1.0.11 respectively.

FIXES:

1. Remove redundant quitonerror keyword argument from RTCMReader._parse_rtcm3()

### RELEASE 1.2.27

CHANGES:

1. Python 3.7 removed from workflows (now end of life)

### RELEASE 1.2.26

ENHANCEMENTS:

1. Add 'parsing' keyword argument option - True = as-is behaviour; False = no parsing (simply output individual binary messages) - thanks to @gabrielecoppi for contribution.
1. sigID added to RXM-SFRBX message definition - thanks to @agagniere for contribution.
1. 9 additional configuration database keys added for NEO-F10T.

### RELEASE 1.2.25

ENHANCEMENTS:

1. CFG-VALSET parsing enhanced to match CFG-VALGET as key value pairs rather than a simple array of bytes:

Before:
```
<UBX(CFG-VALSET, version=0, ram=1, bbr=1, flash=0, action=0, reserved0=0, cfgData_01=1, cfgData_02=0, cfgData_03=82, cfgData_04=64, cfgData_05=128, ...>
```
After:
```
<UBX(CFG-VALSET, version=0, ram=1, bbr=1, flash=0, action=0, reserved0=0, CFG_UART1_BAUDRATE=9600)>
```

### RELEASE 1.2.24

ENHANCEMENTS:

1. 'quitonerror' kwarg added to `UBXReader.parse()`. This is useful e.g. when parsing *.ubx recordings from u-center containing a mixture of GET, SET and POLL message modes (i.e. diagnostic and configuration data in addition to navigation messages). Setting quitonerror to ERR_IGNORE (0) allows you to scan the file for a particular msgmode (e.g. GET) while ignoring other modes.
1. example `ubxfile_ucenter.py` added to illustrate use of quitonerror and msgmode kwargs when iterating *.ubx files.

CHANGES:

1. Bandit code security vulnerability task added to VSCode and GHA workflows

### RELEASE 1.2.23

CHANGES:

1. Minimum dependency version updated for pynmeagps and pyrtcm
1. Minor updates to VSCode task and GitHub actions workflows for pyproject.toml build framework
1. No other functional changes

### RELEASE 1.2.22

CHANGES:

1. `__str__` method enhanced to escape all byte values for clarity e.g. will now return b'\x61\x62\x63' rather than b'abc'
2. `UBXReader.iterate()` method deprecated - use the standard iterator instead e.g. `ubr = UBXReader(**wkargs): for (raw,parse) in ubr: ...`, passing any `quitonerror` or `errorhandler` kwargs to the UBXReader constructor.

### RELEASE 1.2.21

ENHANCEMENTS:

1. Add support for RXM-SPARTN-KEY GET/SET messages.

### RELEASE 1.2.20

FIXES:

1. Add sigId attribute to RXM-RAWX message definition (Fixes #97)

CHANGES:

1. Internal updates for compatibility with pynmeagps>=1.0.18. No functional changes.

### RELEASE 1.2.19

ENHANCEMENTS:

1. New utility methods added:

- `latlon2dms()` - converts decimal lat/lon to degrees, minutes, decimal seconds format e.g. "53°20′45.6″N", "2°32′46.68″W"
- `latlon2dmm()` - converts decimal lat/lon to degrees, decimal minutes format e.g. "53°20.76′N", "2°32.778′W"
- `ecef2llh()` - converts ECEF (X, Y, Z) coordinates to geodetic (lat, lon, height) coordinates
- `llh2ecef()` - converts geodetic (lat, lon, helght) coordinates to ECEF (X, Y, Z) coordinates
- `haversine()` - finds spherical distance in km between two sets of (lat, lon) coordinates


### RELEASE 1.2.18

CHANGES:

1. Min pyrtcm version updated to v1.0.0.
2. Min pynmeagps version updated to v1.0.17.
3. shields.io build status badge URL updated.

No other functional changes.

### RELEASE 1.2.17

ENHANCEMENTS:

1. Handling of legacy CFG-TP5 POLL message enhanced to support alternate payload formats (one with tpIdx parameter, the other without). To specify tpIdx value, use `payload` keyword e.g. `msg = UBXMessage('CFG', 'CFG-TP5', POLL, payload=b'\x01')`.

### RELEASE 1.2.16

ENHANCEMENTS:

1. Further enhancements in support of u-center .ubx log files which include receiver configuration poll response data - including CFG-VALGET poll responses for undocumented Generation 9 configuration database keys. This hopefully resolves the earlier `UBXMessageError: Undefined configuration database key` and `KeyError` errors when attempting to parse u-center .ubx log files.

### RELEASE 1.2.15

ENHANCEMENTS:

1. Add support for u-blox debug and tracking messages (UBX message classes x03, x08 & x0c, in addition to a handful of messages in the MON x0a and SEC x27 classes). These are the message types that are enabled by invoking debug mode in u-center. **NB:** the payload definitions for these classes are not publicly documented - pyubx2 simply parses them to a nominal byte array.

CHANGES:

1. The `gnssdump` CLI utility has now been moved to the `pygnssutils` library and enhanced with additional features.
2. Test cases amended to reflect additional precision output by `pynmeagps` NMEA parser v1.0.15.

### RELEASE 1.2.14

ENHANCEMENTS:

1. Added message definitions for NAV2-SLAS, NAV2-SVIN and NAV2-TIMEQZSS.
2. Modify handling of ESF-MEAS SET messages to use appropriate data group dimension based on values of `calibTtagValid` and `numMeas` bitfields. If `calibTtagValid` is True, `numMeas` is automatically incremented by 1 to cater for the additional appended calibration dataField (`dataType` = 0). See test cases `testESFMEASSET0` and `testESFMEASSET1` in [`/tests/set_specialcases.py`](https://github.com/semuconsulting/pyubx2/blob/master/tests/test_specialcases.py) for illustrations of how this works.

FIXES:

1. Minor amendment to correctly parse X24 bitfields as bytes (applies to ESF-CAL and ESF-MEAS messages).


### RELEASE 1.2.13

ENHANCEMENTS:

1. Message definitions added: `ESF-CAL`, `RXM-MEAS20`, `RXM-MEAS50`, `RXM-MEASC12`, `RXM-MEASD12`.
2. 43 new configuration database keys added, covering outstanding keys from LEA-F9T, MAX-M10S, NEO-D9C, NEO-D9S, NEO-M10S, NEO-M9L, NEO-M9N, NEO-M9V, ZED-F9-LAP, ZED-F9, ZED-F9H, ZED-F9K, ZED-F9P and ZED-F9R. To the best of my knowledge this encompasses all available 9th and 10th generation u-blox GNSS devices as at June 2022.

### RELEASE 1.2.12

ENHANCEMENTS:

1. `NAV-TIMENAVIC` and `NAV2-TIMENAVIC` message definitions and corresponding configuration database keyes (from ZED-F9T) added - thanks to @alinsavix for contribution.

CHANGES:

1. Internal de-duplication of code in `ubxtypes_get.py` between NAV and NAV2 message definitions.
2. Add setup classifier for Python 3.11.

### RELEASE 1.2.11

ENHANCEMENTS:

1. `GNSSStreamer` class at heart of `gnssdump` CLI utility enhanced to allow a variety
of writeable output medium to be used as an external protocol handler for NMEA, UBX
and/or RTCM protocols. Acceptable output media types include Serial, File (text or
binary), socket or Queue. Essentially this means that `gnssdump` can write its output
data to any of these media rather than to sys.stdout (terminal).
2. New example `gnssserver.py` added to `/examples` folder. This utilises the enhanced
`GNSSStreamer` class to implement a simple but fully-functional command-line TCP Socket
Server or NTRIP Server.

### RELEASE 1.2.10

ENHANCEMENTS:

1. Add socket reading capability to `gnssdump` CLI utility.
2. Enhance test coverage of socket reader functionality.

### RELEASE 1.2.9

ENHANCEMENTS:

1. Add capability to read from TCP/UDP socket as well as serial stream. Utilises a SocketStream
utility class to allow sockets to be read using standard stream-like read(bytes) and readline() 
methods.

FIXES:

1. Fix typo in NAV2-SAT message definition (`reserved0` is now U2 rather than I1).

### RELEASE 1.2.8

ENHANCEMENTS:

1. Add support for NAV-PL message type (new to HPG 1.30). Thanks to @ArrEssJay for contribution.

### RELEASE 1.2.7

ENHANCEMENTS:

1. `pyubx2` now capable of fully parsing RTCM3 messages via the `pyrtcm` library (`pyrtcm>=0.2.5`).

CHANGES:

1. Remove support for Python 3.6, now end of life (should still work fine on 3.6 but no longer actively tested on this version)

### RELEASE 1.2.6

ENHANCEMENTS:

1. Parsing of NAV-HPPOSECEF and NAV-HPPOSLLH messages enhanced to render standard and high precision elements as single high precision attributes, in accordance with the interface specification e.g.
```lat = (lat + latHp * 0.01) * 1e-7```
2. Applies to the following attributes: ```lat``` + ```latHp```, ```lon``` + ```lonHp```, ```height``` + ```heightHp```, ```hMSL``` + ```hMSLHp```, ```ecefX``` + ```ecefXHp```, ```ecefY``` + ```ecefYHp```, ```ecefZ``` + ```ecefZHp```.
3. NB: Dimensions in interface specification have been retained i.e. NAV-HPPOSLLH returns height in mm, NAV-HPPOSECEF returns height in cm.
4. Rounding precision for scaled attributes increased to 12 dp from 8 dp.

### RELEASE 1.2.5

FIXES:

1. Fix issue where presence of RTCM3 data in input stream could cause iterator to fail - thanks to @flytrex-vadim for contributions.

ENHANCEMENTS:

1. `UBXReader` can now accommodate any RTCM3 data in the input stream, alongside UBX and/or NMEA data. It can read the RTCM3 message, verify the CRC (if the `validate` flag is set to VALCKSUM), and return a 'stub' `RTCMMessage` object containing the raw (undecoded) payload e.g. `<RTCM3(1005)>`. **NOTE THAT** `pyubx2` does not decode the RTCM3 payload (*other than the message type*) and there are no current plans to add such functionality.

### RELEASE 1.2.4

ENHANCEMENTS:

1. By popular request, **`UBXReader` now optionally streams NMEA data (via the companion `pynmeagps` library)** in addition to UBX. The `UBXReader.read()` method has been internally refactored to allow for configurable protocol filtering and error handling.
1. New CLI utility `gnssdump` added. This leverages the new `UBXReader.read()` functionality to parse both NMEA and UBX data from any data stream (including Serial and File) to the terminal or to designated NMEA and/or UBX protocol handlers. The utility implements a new `GNSSStreamer` class which may also be invoked within application code (see examples).  `gnssdump` renders the older `ubxdump` and `nmeadump` CLI utilities obsolete and these will be removed in future versions. `gnssdump` requires the `pyserial` library in addition to `pyubx2` and `pynmeagps` (these will be installed automatically via pip).
4. A new helper method `hextable()` has been added to `ubxhelpers.py` which formats raw (binary) data into tabular hexadecimal format, similar to that used in most hex editors.


### RELEASE 1.2.3

ENHANCEMENTS:

1. Following UBX message payload definitions added: AID-DATA, AID-ALP, AID-ALPSRV, AID-REQ, MON-SYS, NAV-PVAT, NAV2-EELL, NAV2-PVAT, RXM-ALM, RXM-COR, RXM-EPH, RXM-POSREQ, RXM-QZSSL6, RXM-SFRB, RXM-SPARTN, RXM-SPARTN-KEY, RXM-TM.
2. Several missing configdb keys added - many thanks to cturvey (clive1) for contributions.

### RELEASE 1.2.2

FIXES:

1. ESF-STATUS payload definition corrected.

### RELEASE 1.2.1

FIXES:

1. UTC offset corrected in `iTOW2UTC` helper method.

### RELEASE 1.2.0

ENHANCEMENTS:

1. SIGNIFICANT CHANGE - Scaling factors have now been added to payload definitions, obviating the need to apply manual scaling factors to pyubx2 inputs or outputs. To define a scaled attribute, define the attribute type as a list of [attribute type as string (I1, U2, etc.), scaling factor as float e.g. 1e-7].

**NB:** If you're using the [PyGPSClient](https://github.com/semuconsulting/PyGPSClient) application, this will need to be updated to v1.1.2 or later to accommodate the new scaling factors in pyubx2 v1.2.0

e.g.

BEFORE (no scaling):

```
    "NAV-PVT": {
        ... ,
        "lon": I4,
        "lat": I4,
        ... ,
```

<UBX(NAV-PVT, ... , lon=-21602964, lat=532566912, ...)>

AFTER (scale factor of 1e-7):

```
    "NAV-PVT": {
        ... ,
        "lon": [I4, 0.0000001],
        "lat": [I4, 0.0000001],
        ... ,
```

<UBX(NAV-PVT, ... , lon=-2.1602964, lat=53.2566912, ...)>

FIXES:

1. Various payload fixes and updates (mainly typos): MON-MSGPP, CFG-DAT, CFG-EKF, CFG-NAVX5, CFG-NMEA, CFG-PMS, CFG-PRT, CFG-RST, CFG-TP5, CFG-USB
2. Add support for older message versions: NAV-AOPSTATUS  

### RELEASE 1.1.7

ENHANCEMENTS:

1. Add NAV2 payload definitions.
2. De-duplicate GET and SET CFG message payload definitions, and other minor streamlining.

FIXES:

1. Correct various payload definitions: CFG-ESFALG, NAV-RELPOSNED v0, RXM-PMREQ, RXM-SVSI, SEC-SIGN, TIM-SET.

### RELEASE 1.1.6

ENHANCEMENTS:

FIXES:

1. Add omitted configuration database items to ubxtypes_configdb.py for ZED-F9* and M10-S devices.

### RELEASE 1.1.5

ENHANCEMENTS:

1. Legacy (pre-v1) args removed from UBXReader.parse() - only accepts kwargs now.
2. Minor code and test case rationalisation.

FIXES:

1. Fix bitfield definitions in CFG-PM2 - thanks to contributors.

### RELEASE 1.1.4

ENHANCEMENTS:
1. Performance benchmarking utility `benchmark.py` added to examples.
2. Python 3.10 support added to `setup.py` and GitHub Actions workflow.
3. Minor code clarifications & pylint advisories.

FIXES:
1. Minor fixes to bitfield definitions in CFG-CFG, CFG-PVT and NAV-SOL - thanks to all contributors.

### RELEASE 1.1.3

ENHANCEMENTS:

1. Extend POLL message types to include NAV - thanks for Nerolf05 for contribution.
2. Add bitfield definitions for TIM (timing) GET messages.

FIXES:

1. Fix payload for LOG-FINDTIME SET message (incorrect u-blox documentation) - thanks to qcabrol for contribution.

### RELEASE 1.1.2

ENHANCEMENTS:

1. Add bitfield definitions for ESF External Sensor Fusion, HNR High Rate Navigation and LOG messages.

FIXES:

1. Fix ESF-MEAS parsing with calibTtagValid flag setting (if calibTtagValid = 1, the final dataField contains the calibTtag).
2. Fix NAV-SAT 'flags' bitfield parsing.

### RELEASE 1.1.1

ENHANCEMENTS:

1. Added new optional boolean keyword argument `parsebitfield` to `UBXReader` and `UBXMessage` constructors and `UBXReader.parse()` static method. If True (the default), `pyubx2` parses bitfields (type 'X' attributes) as individual bit flags. If False, bitfields are left as byte sequences (i.e. same behaviour as `pyubx2` <=1.0.16)

### RELEASE 1.1.0

ENHANCEMENTS:

1. New functionality added in `ubxmessage.py` to parse individual bit flags in bitfield ('X' type) attributes, where defined. For example, the NAV-PVT attribute `valid` (X1) is now parsed as four individual bit flags: `validDate` (U1), `validTime` (U1), `fullyResolved` (U1) and `validMag` (U1).

2. CFG, NAV & MON payload definitions updated in `ubxtypes_get.py` and `ubxtypes_set.py` to model bitfield ('X' type) attributes as groups of individual bit flags. Payload definitions for other message categories (MGA, RXM, etc.) will be updated in a subsequent release (contributions welcome).

3. UBX messages can also be created using individual bit flag keywords.

4. **NB:** If you're using the associated graphical client PyGPSClient, this will need to be upgraded to v1.1.0 to accommodate the pyubx2 changes.

### RELEASE 1.0.16

ENHANCEMENTS:

1. Message filter option added to ubxdump command line utility. See README for usage.

2. New payload attribute type "A" added for byte arrays (e.g. MON-SPAN spectrum attribute).

3. For ease of processing and charting, MON-SPAN spectrum attribute now parsed as a single array of integers per Rf block e.g. `spectrum_01[]` rather than as 256 separate integers per Rf block e.g. `spectrum_01_01`, `spectrum_01_02`, etc. 

### RELEASE 1.0.15

ENHANCEMENTS:

1. The ubxdump.py example has been moved into the pyubx2cli module and configured as a setup entry point. It is now available as a simple command line utility. See README for usage.

### RELEASE 1.0.14

ENHANCEMENTS:

1. Additional configuration parameters added for NEO-D9S, ZED-F9K, ZED-F9P & ZED-F9R Receivers:
   CFG_NAVHPG, CFG_PMP, CFG_RTCM, CFG_SFCORE, CFG_SFIMU, CFG_SFODO

### RELEASE 1.0.13

FIXES:

1. CFG-DAT SET payload definition corrected.

### RELEASE 1.0.12

FIXES:

1. Fix CFG-NAVX5 payload definition - thanks to Nerolf05 for contribution.

### RELEASE 1.0.11

FIXES:

1. Fix NAV-RELPOSNED payload definition - thanks to nikitamankovskii for contribution.

### RELEASE 1.0.10

FIXES:

1. Fix typo error in NAV-SBAS payload - thanks to Nerofl05 for contribution.

ENHANCEMENTS:

1. Add msgmode getter method to `ubxmessage.py` -  - thanks to Nerofl05 for contribution.

### RELEASE 1.0.9

ENHANCEMENTS:

1. Add CFG_BDS_USE_PRN_1_TO_5 to list of configuration keyIDs in ubxtypes_configdb.py - thanks to Nerolf05 for contribution.

FIXES:

1. Fix incorrect CFG-TMODE configuration keyIDs in ubxtypes_configdb.py.

### RELEASE 1.0.8

ENHANCEMENTS:

1. Add following GET/SET message types: CFG-ESFALG, CFG-ESFA, CFG-ESFG, CFG-ESFWT, CFG-HNR, CFG-SENIF, CFG-SLAS

FIXES:

1. Fix incorrect HNR-PVT payload definition

### RELEASE 1.0.7

ENHANCEMENTS:

1. Addition CFG-SIGNAL L2 keys added to `ubxtypes_configdb.py` - thanks to horace1024 for contribution.

### RELEASE 1.0.6

ENHANCEMENTS:

1. UBXReader updated to accept **kwargs: 'ubxonly' and 'msgmode'. Will continue to accept *args for backwards compatibility, but these are now deprecated and may be removed in future versions.
2. Minor enhancements to nominal value assignments - floats will now get nominal value of 0.0.

### RELEASE 1.0.5

ENHANCEMENTS:

1. Added additional helper method `get_bits()` to find value of specified (masked) bit(s) in a UBX bitfield ('X') attribute. See docstring for usage.
2. Docstrings updated.

### RELEASE 1.0.4

Some refactoring of static and helper methods. Improved Sphinx-compliant docstrings.

ENHANCEMENTS:

1. Static parse() method moved from UBXMessage to UBXReader. **NB:** If you were invoking parse() indirectly via the `UBXReader.read()` method, the change is transparent. If you were invoking `UBXMessage.parse()` directly, this will need to be changed to `UBXReader.parse()`. **NB:** If you're using PyGPSClient, this will need to be updated to v0.2.27-beta.
2. Static `calc_checksum()` and `isvalid_checksum()` methods moved from UBXMessage to ubxhelpers.py as stand-alone methods. 
3. Minor enhancements to mixed data stream validation and exception reporting.
4. Docstrings updated for better sphinx-apidoc compliance.

### RELEASE 1.0.3

FIXES:

1. Fixed bug in UBXReader.read() which cause looping with certain mixed protocol streams.

### RELEASE 1.0.2

Code streamlining.

1. De-duplicate CFG-MSG definitions in ubxtypes_core.py. Definitions UBX_CONFIG_CATEGORIES & UBX_CONFIG_MESSAGES
are now incorporated into UBX_CLASSES & UBX_MSGIDS. NB: PyGPSClient GUI will require update to v0.2.23.

### RELEASE 1.0.1

1. Update development status to Production/Stable.

### RELEASE 1.0.0

Marked to major version 1.0.0.
