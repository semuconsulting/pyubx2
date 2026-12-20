"""
UBX Protocol GET output payload definitions.

THESE ARE THE PAYLOAD DEFINITIONS FOR _GET_ MESSAGES _FROM_ THE RECEIVER
(e.g. Periodic Navigation Data; Poll Responses; Info messages).

Created on 27 Sep 2020

Information sourced from public domain u-blox Interface Specifications © 2013-2026, u-blox AG

:author: semuadmin (Steve Smith)
"""

# pylint: disable=too-many-lines, line-too-long

from pyubx2.ubxtypes_core import (
    _PMPLEN,
    _VARIABLE,
    CH,
    E1_N1,
    E1_N2,
    E1_N3,
    E1_N4,
    E1_N5,
    E1_N6,
    E1_N7,
    E1_N9,
    P2_N6,
    P2_N8,
    P2_N12,
    P2_N16,
    P2_N21,
    P2_N24,
    P2_N32,
    A,
    C,
    I,
    R,
    U,
    X,
)

UBX_PAYLOADS_GET = {
    "ACK-ACK": {"clsID": (U, 1), "msgID": (U, 1)},
    "ACK-NAK": {"clsID": (U, 1), "msgID": (U, 1)},
    # ********************************************************************
    # AssistNow Aiding Messages: i.e. Ephemeris, Almanac, other A-GPS data input.
    # Messages in the AID class are used to send GPS aiding data to the receiver
    # AID messages are deprecated in favour of MGA messages in >=Gen8
    "AID-ALM": {
        "svid": (U, 4),
        "week": (U, 4),
        "optBlock": (_VARIABLE, {"dwrd": (U, 4)}),
    },
    "AID-AOP": {"gnssId": (U, 1), "svId": (U, 1), "reserved1": (U, 2), "data": (U, 64)},
    "AID-EPH": {
        "svid": (U, 4),
        "how": (U, 4),
        "sf_grp": (
            _VARIABLE,
            {
                "sf1d1": (U, 4),
                "sf1d2": (U, 4),
                "sf1d3": (U, 4),
                "sf1d4": (U, 4),
                "sf1d5": (U, 4),
                "sf1d6": (U, 4),
                "sf1d7": (U, 4),
                "sf1d8": (U, 4),
                "sf2d1": (U, 4),
                "sf2d2": (U, 4),
                "sf2d3": (U, 4),
                "sf2d4": (U, 4),
                "sf2d5": (U, 4),
                "sf2d6": (U, 4),
                "sf2d7": (U, 4),
                "sf2d8": (U, 4),
                "sf3d1": (U, 4),
                "sf3d2": (U, 4),
                "sf3d3": (U, 4),
                "sf3d4": (U, 4),
                "sf3d5": (U, 4),
                "sf3d6": (U, 4),
                "sf3d7": (U, 4),
                "sf3d8": (U, 4),
            },
        ),
    },
    "AID-HUI": {
        "health": (X, 4),
        "utcA0": (R, 8),
        "utcA1": (R, 8),
        "utcTOW": (I, 4),
        "utcWNT": (I, 2),
        "utcLS": (I, 2),
        "utcWNF": (I, 2),
        "utcDNs": (I, 2),
        "utcLSF": (I, 2),
        "utcSpare": (I, 2),
        "klobA0": (R, 4),
        "klobA1": (R, 4),
        "klobA2": (R, 4),
        "klobA3": (R, 4),
        "klobB0": (R, 4),
        "klobB1": (R, 4),
        "klobB2": (R, 4),
        "klobB3": (R, 4),
        "flags": (X, 4),
    },
    "AID-INI": {
        "ecefXOrLat": (I, 4),
        "ecefYOrLon": (I, 4),
        "ecefZOrAlt": (I, 4),
        "posAcc": (U, 4),
        "tmCfg": (X, 2),
        "wn": (U, 2),
        "tow": (U, 4),
        "towNs": (I, 4),
        "tAccMs": (U, 4),
        "tAccNs": (U, 4),
        "clkDOrFreq": (I, 4),
        "clkDAccOrFreqAcc": (U, 4),
        "flags": (X, 4),
    },
    "AID-ALP-ACK": {
        "acknak": (U, 1),
    },
    "AID-ALP": {
        "predTow": (U, 4),
        "predDur": (U, 4),
        "age": (I, 4),
        "predWno": (U, 2),
        "almWno": (U, 2),
        "reserved1": (U, 4),
        "svs": (U, 1),
        "reserved2": (U, 1),
        "reserved3": (U, 1),
        "reserved4": (U, 1),
    },
    "AID-ALPSRV-REQ": {  # ALP client requests AlmanacPlus data from server
        "idSize": (U, 1),
        "type": (U, 1),  # must not be 0xFF
        "ofs": (U, 2),
        "size": (U, 2),
        "fileId": (U, 2),
        "dataSize": (U, 2),
        "id1": (U, 1),
        "id2": (U, 1),
        "id3": (U, 4),
    },
    "AID-ALPSRV-SEND": {  # ALP client sends AlmanacPlus data to server
        "idSize": (U, 1),
        "type": (U, 1),  # must be 0xFF
        "ofs": (U, 2),
        "size": (U, 2),
        "fileId": (U, 2),
        "data_grp": (
            "size",
            {
                "data": (U, 2),
            },
        ),
    },
    # ********************************************************************
    # Configuration Input Messages: i.e. Set Dynamic Model, Set DOP Mask, Set Baud Rate, etc..
    # Messages in the CFG class are used to configure the receiver and read out current configuration values. Any
    # messages in the CFG class sent to the receiver are either acknowledged (with message UBX-ACK-ACK) if
    # processed successfully or rejected (with message UBX-ACK-NAK) if processing unsuccessfully.
    "CFG-ANT": {
        "flags_bit": (
            2,
            {
                "svcs": (U, 1),
                "scd": (U, 1),
                "ocd": (U, 1),
                "pdwnOnSCD": (U, 1),
                "recovery": (U, 1),
            },
        ),
        "pins_bit": (
            2,
            {
                "pinSwitch": (U, 5),
                "pinSCD": (U, 5),
                "pinOCD": (U, 5),
                "reconfig": (U, 1),
            },
        ),
    },
    "CFG-BATCH": {
        "version": (U, 1),
        "flags_bit": (
            1,
            {
                "enable": (U, 1),
                "reserved1": (U, 1),
                "extraPvt": (U, 1),
                "extraOdo": (U, 1),
                "reserved2": (U, 1),
                "pioEnable": (U, 1),
                "pioActiveLow": (U, 1),
            },
        ),
        "bufSize": (U, 2),
        "notifThrs": (U, 2),
        "pioId": (U, 1),
        "reserved0": (U, 1),
    },
    "CFG-CFG": {
        "clearMask": (X, 4),
        "saveMask": (X, 4),
        "loadMask": (X, 4),
        "deviceMask_bit": (
            1,
            {
                "devBBR": (U, 1),
                "devFlash": (U, 1),
                "devEEPROM": (U, 1),
                "reserved1": (U, 1),
                "devSpiFlash": (U, 1),
            },
        ),
    },
    "CFG-DAT": {
        "datumNum": (U, 2),
        "datumName": (C, 6),
        "majA": (R, 8),
        "flat": (R, 8),
        "dX": (R, 4),
        "dY": (R, 4),
        "dZ": (R, 4),
        "rotX": (R, 4),
        "rotY": (R, 4),
        "rotZ": (R, 4),
        "scale": (R, 4),
    },
    "CFG-DGNSS": {
        "dgnssMode": (U, 1),
        "reserved0": (U, 3),
    },
    "CFG-DOSC": {
        "version": (U, 1),
        "numOsc": (U, 1),
        "reserved1": (U, 2),
        "osc_grp": (
            "numOsc",
            {  # repeating group * numOsc
                "oscId": (U, 1),
                "reserved2": (U, 1),
                "flags_bit": (
                    2,
                    {
                        "isCalibrated": (U, 1),
                        "controlIf": (U, 4),
                    },
                ),
                "freq": (U, 4, 0.25),
                "phaseOffset": (I, 4),
                "withTemp": (U, 4, P2_N8),
                "withAge": (U, 4, P2_N8),
                "timeToTemp": (U, 2),
                "reserved3": (U, 2),
                "gainVco": (I, 4, P2_N16),
                "gainUncertainty": (U, 1, P2_N8),
                "reserved4": (U, 3),
            },
        ),
    },
    "CFG-DYNSEED": {
        "version": (U, 1),
        "reserved1": (U, 3),
        "seedHi": (U, 4),
        "seedLo": (U, 4),
    },
    "CFG-EKF": {
        "disableEkf": (U, 1),
        "actionFlags_bit": (
            1,
            {
                "reserved0": (U, 1),
                "clTab": (U, 1),
                "clCalib": (U, 1),
                "reserved1": (U, 1),
                "nomTacho": (U, 1),
                "nomGyro": (U, 1),
                "setTemp": (U, 1),
                "dir": (U, 1),
            },
        ),
        "configFlags_bit": (
            1,
            {
                "pulsesPerM": (U, 1),
                "userSerWt": (U, 1),
            },
        ),
        "inverseFlags_bit": (
            1,
            {
                "invDir": (U, 1),
                "invGyro": (U, 1),
            },
        ),
        "reserved2": (U, 4),
        "nomPPDist": (U, 2),
        "nomZero": (U, 2),
        "nomSens": (U, 1),
        "rmsTemp": (U, 1, E1_N1),
        "tempUpdate": (U, 2),
    },
    "CFG-ESFALG": {
        "bitfield_bit": (
            4,
            {
                "version": (U, 8),
                "doAutoMntAlg": (U, 1),
            },
        ),
        "yaw": (U, 4, E1_N2),
        "pitch": (I, 2, E1_N2),
        "roll": (I, 2, E1_N2),
    },
    "CFG-ESFA": {
        "version": (U, 1),
        "reserved1": (U, 9),
        "accelRmsThdl": (U, 1, P2_N6),
        "frequency": (U, 1),
        "latency": (U, 2),
        "accuracy": (U, 2, E1_N4),
        "reserved2": (U, 4),
    },
    "CFG-ESFG": {
        "version": (U, 1),
        "reserved1": (U, 7),
        "tcTableSaveRate": (U, 2),
        "gyroRmsThdl": (U, 1, P2_N8),
        "frequency": (U, 1),
        "latency": (U, 2),
        "accuracy": (U, 2, E1_N3),
        "reserved2": (U, 4),
    },
    "CFG-ESFGWT": {
        "flags_bit": (
            2,
            {
                "reserved0": (U, 12),
                "setVehicle": (U, 1),
                "setTime": (U, 1),
                "setWt": (U, 1),
            },
        ),
        "id": (U, 2),
        "wtFactor": (U, 4, E1_N6),
        "reserved1": (U, 4),
        "wtQuantError": (U, 4, E1_N6),
        "timeTagFactor": (U, 4, E1_N6),
        "wtCountMax": (U, 4),
        "timeTagMax": (U, 4),
        "wtLatency": (U, 2),
        "reserved2": (U, 2),
        "wtFrequency": (U, 1),
        "reserved3": (U, 1),
        "speedDeadBand": (U, 2),
        "reserved4": (U, 4),
        "reserved5": (U, 4),
    },
    "CFG-ESFWT": {
        "version": (U, 1),
        "flags1_bit": (
            1,
            {
                "combineTicks": (U, 1),
                "reserved3": (U, 3),
                "useWtSpeed": (U, 1),
                "dirPinPol": (U, 1),
                "useWtPin": (U, 1),
            },
        ),
        "flags2_bit": (
            1,
            {
                "autoWtCountMaxOff": (U, 1),
                "autoDirPinPolOff": (U, 1),
                "autoSoftwareWtOff": (U, 1),
                "autoUseWtSpeedOff": (U, 1),
            },
        ),
        "reserved1": (U, 1),
        "wtFactor": (U, 4, E1_N6),
        "wtQuantError": (U, 4, E1_N6),
        "wtCountMax": (U, 4),
        "wtLatency": (U, 2),
        "wtFrequency": (U, 1),
        "flags3_bit": (
            1,
            {
                "reserved3": (U, 4),
                "cntBothEdges": (U, 1),
            },
        ),
        "speedDeadBand": (U, 2),
        "reserved2": (U, 10),
    },
    "CFG-ESRC": {
        "version": (U, 1),
        "numSources": (U, 1),
        "reserved1": (U, 2),
        "source_grp": (
            "numSources",
            {  # repeating group * numSources
                "extInt": (U, 1),
                "sourceType": (U, 1),
                "flags_bit": (
                    2,
                    {
                        "polarity": (U, 1),
                        "gnssUtc": (U, 1),
                    },
                ),
                "freq": (U, 4, 0.25),
                "reserved2": (U, 4),
                "withTemp": (U, 4, P2_N8),
                "withAge": (U, 4, P2_N8),
                "timeToTemp": (U, 2),
                "maxDevLifeTim": (U, 2),
                "offset": (I, 4),
                "offsetUncertainty": (U, 4),
                "jitter": (U, 4),
            },
        ),
    },
    "CFG-FIXSEED": {
        "version": (U, 1),
        "length": (U, 1),
        "reserved1": (U, 2),
        "seedHi": (U, 4),
        "seedLo": (U, 4),
        "seed_grp": (
            "length",
            {"classId": (U, 1), "msgId": (U, 1)},
        ),  # repeating group * length
    },
    "CFG-FXN": {
        "flags_bit": (
            4,
            {
                "reserved0": (U, 1),
                "sleep": (U, 1),
                "reserved2": (U, 1),
                "absAlign": (U, 1),
                "onOff": (U, 1),
            },
        ),
        "tReacq": (U, 4),
        "tAcq": (U, 4),
        "tReacqOff": (U, 4),
        "tAcqOff": (U, 4),
        "tOn": (U, 4),
        "tOff": (U, 4),
        "reserved1": (U, 4),
        "baseTow": (U, 4),
    },
    "CFG-GEOFENCE": {
        "version": (U, 1),
        "numFences": (U, 1),
        "confLvl": (U, 1),
        "reserved0": (U, 1),
        "pioEnabled": (U, 1),
        "pinPolarity": (U, 1),
        "pin": (U, 1),
        "reserved1": (U, 1),
        "fence_grp": (
            "numFences",
            {
                "lat": (I, 4, E1_N7),
                "lon": (I, 4, E1_N7),
                "radius": (U, 4, E1_N2),
            },  # repeating group * numFences
        ),
    },
    "CFG-GNSS": {
        "msgVer": (U, 1),
        "numTrkChHw": (U, 1),
        "numTrkChUse": (U, 1),
        "numConfigBlocks": (U, 1),
        "block_grp": (
            "numConfigBlocks",
            {  # repeating group * numConfigBlocks
                "gnssId": (U, 1),
                "resTrkCh": (U, 1),
                "maxTrkCh": (U, 1),
                "reserved0": (U, 1),
                "flags_bit": (
                    4,
                    {
                        "enable": (U, 1),
                        "reserved1": (U, 7),
                        "reserved2": (U, 8),
                        "sigCfMask": (U, 8),
                        "reserved3": (U, 8),
                    },
                ),
            },
        ),
    },
    "CFG-HNR": {
        "highNavRate": (U, 1),
        "reserved1": (U, 3),
    },
    "CFG-INF": {
        "protocolID": (U, 1),
        "reserved0": (U, 3),
        "infMask_grp": (
            6,
            {
                "infMsgMask_bit": (
                    1,
                    {
                        "enableError": (U, 1),
                        "enableWarning": (U, 1),
                        "enableNotice": (U, 1),
                        "enableTest": (U, 1),
                        "enableDebug": (U, 1),
                    },
                ),
            },
        ),
    },
    "CFG-ITFM": {
        "config_bit": (
            4,
            {
                "bbThreshold": (U, 4),
                "cwThreshold": (U, 5),
                "algorithmBits": (U, 22),
                "enable": (U, 1),
            },
        ),
        "config2_bit": (
            4,
            {
                "generalBits": (U, 12),
                "antSetting": (U, 2),
                "enable2": (U, 1),
            },
        ),
    },
    "CFG-LOGFILTER": {
        "version": (U, 1),
        "flags_bit": (
            1,
            {
                "recordEnabled": (U, 1),
                "psmOncePerWakupEnabled": (U, 1),
                "applyAllFilterSettings": (U, 1),
            },
        ),
        "minInterval": (U, 2),
        "timeThreshold": (U, 2),
        "speedThreshold": (U, 2),
        "positionThreshold": (U, 4),
    },
    "CFG-MSG": {
        "msgClass": (U, 1),
        "msgID": (U, 1),
        "rateDDC": (U, 1),
        "rateUART1": (U, 1),
        "rateUART2": (U, 1),
        "rateUSB": (U, 1),
        "rateSPI": (U, 1),
        "reserved": (U, 1),
    },
    "CFG-NAV5": {
        "mask_bit": (
            2,
            {
                "dyn": (U, 1),
                "minEl": (U, 1),
                "posFixMode": (U, 1),
                "drLim": (U, 1),
                "posMask": (U, 1),
                "timeMask": (U, 1),
                "staticHoldMask": (U, 1),
                "dgpsMask": (U, 1),
                "cnoThreshold": (U, 1),
                "reserved0": (U, 1),
                "utc": (U, 1),
            },
        ),
        "dynModel": (U, 1),
        "fixMode": (U, 1),
        "fixedAlt": (I, 4, E1_N2),
        "fixedAltVar": (U, 4, E1_N4),
        "minElev": (I, 1),
        "drLimit": (U, 1),
        "pDop": (U, 2, E1_N1),
        "tDop": (U, 2, E1_N1),
        "pAcc": (U, 2),
        "tAcc": (U, 2),
        "staticHoldThresh": (U, 1),
        "dgnssTimeOut": (U, 1),
        "cnoThreshNumSVs": (U, 1),
        "cnoThresh": (U, 1),
        "reserved0": (U, 2),
        "staticHoldMaxDist": (U, 2),
        "utcStandard": (U, 1),
        "reserved1": (U, 5),
    },
    "CFG-NAVX5": {
        "version": (U, 2),
        "mask1_bit": (
            2,
            {
                "reserved9": (U, 2),
                "minMax": (U, 1),
                "minCno": (U, 1),
                "reserved10": (U, 2),
                "initial3dfix": (U, 1),
                "reserved11": (U, 2),
                "wknRoll": (U, 1),
                "ackAid": (U, 1),
                "reserved12": (U, 2),
                "ppp": (U, 1),
                "aop": (U, 1),
            },
        ),
        "mask2_bit": (
            4,
            {
                "reserved13": (U, 6),
                "adr": (U, 1),
                "sigAttenComp": (U, 1),
            },
        ),
        "reserved0": (U, 2),
        "minSVs": (U, 1),
        "maxSVs": (U, 1),
        "minCNO": (U, 1),
        "reserved1": (U, 1),
        "iniFix3D": (U, 1),
        "reserved2": (U, 2),
        "ackAiding": (U, 1),
        "wknRollover": (U, 2),
        "sigAttenCompMode": (U, 1),
        "reserved3": (U, 1),
        "reserved4": (U, 2),
        "reserved5": (U, 2),
        "usePPP": (U, 1),
        "aopCfg": (U, 1),
        "reserved6": (U, 2),
        "aopOrbMaxErr": (U, 2),
        "reserved7": (U, 4),
        "reserved8": (U, 3),
        "useAdr": (U, 1),
    },
    "CFG-NMEAvX": {  # deprecated length 4
        "filter_bit": (
            1,
            {
                "posFilt": (U, 1),
                "mskPosFilt": (U, 1),
                "timeFilt": (U, 1),
                "dateFilt": (U, 1),
                "gpsOnlyFilter": (U, 1),
                "trackFilt": (U, 1),
            },
        ),
        "nmeaVersion": (U, 1),
        "numSV": (U, 1),
        "flags_bit": (
            1,
            {
                "compat": (U, 1),
                "consider": (U, 1),
                "limit82": (U, 1),
                "highPrec": (U, 1),
            },
        ),
    },
    "CFG-NMEAv0": {  # v0 deprecated length 12
        "filter_bit": (
            1,
            {
                "posFilt": (U, 1),
                "mskPosFilt": (U, 1),
                "timeFilt": (U, 1),
                "dateFilt": (U, 1),
                "gpsOnlyFilter": (U, 1),
                "trackFilt": (U, 1),
            },
        ),
        "nmeaVersion": (U, 1),
        "numSV": (U, 1),
        "flags_bit": (
            1,
            {
                "compat": (U, 1),
                "consider": (U, 1),
                "limit82": (U, 1),
                "highPrec": (U, 1),
            },
        ),
        "gnssToFilter_bit": (
            4,
            {
                "gps": (U, 1),
                "sbas": (U, 1),
                "galileo": (U, 1),
                "reserved2": (U, 1),
                "qzss": (U, 1),
                "glonass": (U, 1),
                "bBeidou": (U, 1),
            },
        ),
        "svNumbering": (U, 1),
        "mainTalkerId": (U, 1),
        "gsvTalkerId": (U, 1),
        "version": (U, 1),
    },
    "CFG-NMEA": {  # preferred version length 20
        "filter_bit": (
            1,
            {
                "posFilt": (U, 1),
                "mskPosFilt": (U, 1),
                "timeFilt": (U, 1),
                "dateFilt": (U, 1),
                "gpsOnlyFilter": (U, 1),
                "trackFilt": (U, 1),
            },
        ),
        "nmeaVersion": (U, 1),
        "numSV": (U, 1),
        "flags_bit": (
            1,
            {
                "compat": (U, 1),
                "consider": (U, 1),
                "limit82": (U, 1),
                "highPrec": (U, 1),
            },
        ),
        "gnssToFilter_bit": (
            4,
            {
                "gps": (U, 1),
                "sbas": (U, 1),
                "galileo": (U, 1),
                "reserved2": (U, 1),
                "qzss": (U, 1),
                "glonass": (U, 1),
                "beidou": (U, 1),
            },
        ),
        "svNumbering": (U, 1),
        "mainTalkerId": (U, 1),
        "gsvTalkerId": (U, 1),
        "version": (U, 1),
        "bdsTalkerId": (C, 2),
        "reserved1": (U, 6),
    },
    "CFG-ODO": {
        "version": (U, 1),
        "reserved0": (U, 3),
        "flags_bit": (
            1,
            {
                "useODO": (U, 1),
                "useCOG": (U, 1),
                "outLPVel": (U, 1),
                "outLPCog": (U, 1),
            },
        ),
        "odoCfg_bit": (
            1,
            {
                "profile": (U, 3),
            },
        ),
        "reserved1": (U, 6),
        "cogMaxSpeed": (U, 1, E1_N1),
        "cogMaxPosAcc": (U, 1),
        "reserved2": (U, 2),
        "velLpGain": (U, 1),
        "cogLpGain": (U, 1),
        "reserved3": (U, 2),
    },
    "CFG-PM": {
        "version": (U, 1),
        "reserved1": (U, 1),
        "reserved2": (U, 1),
        "reserved3": (U, 1),
        "flags_bit": (
            4,
            {
                "reserved4": (U, 2),
                "interval": (U, 2),
                "exintSelect": (U, 1),
                "extintWake": (U, 1),
                "extintBackup": (U, 1),
                "reserved5": (U, 1),
                "limitPeakCurr": (U, 2),
                "waitTimeFix": (U, 1),
                "updateRTC": (U, 1),
                "updateEPH": (U, 1),
            },
        ),
        "updatePeriod": (U, 4),
        "searchPeriod": (U, 4),
        "gridOffset": (U, 4),
        "onTime": (U, 2),
        "minAcqTime": (U, 2),
    },
    "CFG-PM2": {
        "version": (U, 1),
        "reserved0": (U, 1),
        "maxStartupStateDur": (U, 1),
        "reserved1": (U, 1),
        "flags_bit": (
            4,
            {
                "reserved3": (U, 1),
                "optTarget": (U, 3),
                "extintSel": (U, 1),
                "extintWake": (U, 1),
                "extintBackup": (U, 1),
                "extintInactive": (U, 1),
                "limitPeakCurr": (U, 2),
                "waitTimeFix": (U, 1),
                "updateRTC": (U, 1),
                "updateEPH": (U, 1),
                "reserved4": (U, 3),
                "doNotEnterOff": (U, 1),
                "operationMode": (U, 2),
            },
        ),
        "updatePeriod": (U, 4),
        "searchPeriod": (U, 4),
        "gridOffset": (U, 4),
        "onTime": (U, 2),
        "minAcqTime": (U, 2),
        "reserved2": (U, 20),
        "extintInactivityMs": (U, 4),
    },
    "CFG-PMS": {
        "version": (U, 1),
        "powerSetupValue": (U, 1),
        "period": (U, 2),
        "onTime": (U, 2),
        "reserved0": (U, 2),
    },
    "CFG-PRT": {
        "portID": (U, 1),
        "reserved0": (U, 1),
        "txReady_bit": (
            2,
            {
                "enable": (U, 1),
                "pol": (U, 1),
                "pin": (U, 5),
                "thres": (U, 9),
            },
        ),
        "UARTmode_bit": (
            4,
            {
                "reserved2": (U, 6),
                "charLen": (U, 2),
                "reserved3": (U, 1),
                "parity": (U, 3),
                "nStopBits": (U, 2),
            },
        ),
        "baudRate": (U, 4),
        "inProtoMask_bit": (
            2,
            {
                "inUBX": (U, 1),
                "inNMEA": (U, 1),
                "inRTCM": (U, 1),
                "reserved4": (U, 2),
                "inRTCM3": (U, 1),
            },
        ),
        "outProtoMask_bit": (
            2,
            {
                "outUBX": (U, 1),
                "outNMEA": (U, 1),
                "reserved5": (U, 3),
                "outRTCM3": (U, 1),
            },
        ),
        "flags_bit": (
            2,
            {
                "reserved6": (U, 1),
                "extendedTxTimeout": (U, 1),
            },
        ),
        "reserved1": (U, 2),
    },
    "CFG-PWR": {"version": (U, 1), "reserved1": (U, 3), "state": (U, 4)},
    "CFG-RATE": {"measRate": (U, 2), "navRate": (U, 2), "timeRef": (U, 2)},
    "CFG-RINV": {
        "flags_bit": (
            1,
            {
                "dump": (U, 1),
                "binary": (U, 1),
            },
        ),
        "data_grp": (_VARIABLE, {"data": (U, 1)}),
    },  # repeating group
    "CFG-RXM": {"reserved0": (U, 1), "lpMode": (U, 1)},
    "CFG-SBAS": {
        "mode_bit": (
            1,
            {
                "enabled": (U, 1),
                "test": (U, 1),
            },
        ),
        "usage_bit": (
            1,
            {
                "range": (U, 1),
                "diffCorr": (U, 1),
                "integrity": (U, 1),
            },
        ),
        "maxSBAS": (U, 1),
        "scanmode2_bit": (
            1,
            {
                "PRN152": (U, 1),
                "PRN153": (U, 1),
                "PRN154": (U, 1),
                "PRN155": (U, 1),
                "PRN156": (U, 1),
                "PRN157": (U, 1),
                "PRN158": (U, 1),
            },
        ),
        "scanmode1_bit": (
            4,
            {
                "PRN120": (U, 1),
                "PRN121": (U, 1),
                "PRN122": (U, 1),
                "PRN123": (U, 1),
                "PRN124": (U, 1),
                "PRN125": (U, 1),
                "PRN126": (U, 1),
                "PRN127": (U, 1),
                "PRN128": (U, 1),
                "PRN129": (U, 1),
                "PRN130": (U, 1),
                "PRN131": (U, 1),
                "PRN132": (U, 1),
                "PRN133": (U, 1),
                "PRN134": (U, 1),
                "PRN135": (U, 1),
                "PRN136": (U, 1),
                "PRN137": (U, 1),
                "PRN138": (U, 1),
                "PRN139": (U, 1),
                "PRN140": (U, 1),
                "PRN141": (U, 1),
                "PRN142": (U, 1),
                "PRN143": (U, 1),
                "PRN144": (U, 1),
                "PRN145": (U, 1),
                "PRN146": (U, 1),
                "PRN147": (U, 1),
                "PRN148": (U, 1),
                "PRN149": (U, 1),
                "PRN150": (U, 1),
                "PRN151": (U, 1),
            },
        ),
    },
    "CFG-SENIF": {
        "type": (U, 1),
        "version": (U, 1),
        "flags_bit": (
            2,
            {
                "senConn": (U, 1),
            },
        ),
        "pioConf": (X, 2),
    },
    "CFG-SLAS": {
        "mode_bit": (
            1,
            {
                "enabled": (U, 1),
                "test": (U, 1),
                "raim": (U, 1),
            },
        ),
        "reserved1": (U, 3),
    },
    "CFG-SMGR": {
        "version": (U, 1),
        "minGNSSFix": (U, 1),
        "maxFreqChange": (U, 2),
        "maxPhaseCorrRate": (U, 2),
        "reserved1": (U, 2),
        "freqTolerance": (U, 2),
        "timeTolerance": (U, 2),
        "messageCfg_bit": (
            2,
            {
                "measInternal": (U, 1),
                "measGNSS": (U, 1),
                "measEXTINT0": (U, 1),
                "measEXTINT1": (U, 1),
            },
        ),
        "maxSlewRate": (U, 2),
        "flags_bit": (
            4,
            {
                "disableInternal": (U, 1),
                "disableExternal": (U, 1),
                "preferenceMode": (U, 1),
                "enableGNSS": (U, 1),
                "enableEXTINT0": (U, 1),
                "enableEXTINT1": (U, 1),
                "enableHostMeasInt": (U, 1),
                "enableHostMeasExt": (U, 1),
                "reserved1": (U, 2),
                "useAnyFix": (U, 1),
                "disableMaxSlewRate": (U, 1),
                "issueFreqWarning": (U, 1),
                "issueTimeWarning": (U, 1),
                "TPCoherent": (U, 2),
                "disableOffset": (U, 1),
            },
        ),
    },
    "CFG-SPT": {
        "version": (U, 1),
        "reserved0": (U, 1),
        "sensorId": (U, 2),
        "reserved1": (U, 8),
    },
    "CFG-TMODE": {
        "timeMode": (U, 4),
        "fixedPosX": (I, 4),
        "fixedPosY": (I, 4),
        "fixedPosZ": (I, 4),
        "fixedPosVar": (U, 4),
        "svinMinDur": (U, 4),
        "svinVarLimit": (U, 4),
    },
    "CFG-TMODE2": {
        "timeMode": (U, 1),
        "reserved1": (U, 1),
        "flags_bit": (
            2,
            {
                "lla": (U, 1),
                "altInv": (U, 1),
            },
        ),
        "ecefXOrLat": (I, 4),
        "ecefYOrLon": (I, 4),
        "ecefZOrAlt": (I, 4),
        "fixedPosAcc": (U, 4),
        "svinMinDur": (U, 4),
        "svinAccLimit": (U, 4),
    },
    "CFG-TMODE3": {
        "version": (U, 1),
        "reserved0": (U, 1),
        "flags_bit": (
            2,
            {
                "rcvrMode": (U, 8),
                "lla": (U, 1),
            },
        ),
        "ecefXOrLat": (I, 4),
        "ecefYOrLon": (I, 4),
        "ecefZOrAlt": (I, 4),
        "ecefXOrLatHP": (I, 1),
        "ecefYOrLonHP": (I, 1),
        "ecefZOrAltHP": (I, 1),
        "reserved1": (U, 1),
        "fixedPosAcc": (U, 4),
        "svinMinDur": (U, 4),
        "svinAccLimit": (U, 4),
        "reserved2": (U, 8),
    },
    "CFG-TP": {
        "interval": (U, 4),
        "length": (U, 4),
        "status": (I, 1),
        "timeRef": (U, 1),
        "flags_bit": (
            1,
            {
                "syncMode": (U, 1),
            },
        ),
        "reserved0": (U, 1),
        "antennaCableDelay": (I, 2),
        "rfGroupDelay": (I, 2),
        "userDelay": (I, 4),
    },
    "CFG-TP5": {
        "tpIdx": (U, 1),
        "version": (U, 1),
        "reserved0": (U, 2),
        "antCableDelay": (I, 2),
        "rfGroupDelay": (I, 2),
        "freqPeriod": (U, 4),
        "freqPeriodLock": (U, 4),
        "pulseLenRatio": (U, 4),
        "pulseLenRatioLock": (U, 4),
        "userConfigDelay": (I, 4),
        "flags_bit": (
            4,
            {
                "active": (U, 1),
                "lockGnssFreq": (U, 1),
                "lockedOtherSet": (U, 1),
                "isFreq": (U, 1),
                "isLength": (U, 1),
                "alignToTow": (U, 1),
                "polarity": (U, 1),
                "gridUtcGnss": (U, 4),
                "syncMode": (U, 3),
            },
        ),
    },
    "CFG-TXSLOT": {
        "version": (U, 1),
        "enable_bit": (
            1,
            {
                "enableDDC": (U, 1),
                "enableUART1": (U, 1),
                "enableUART2": (U, 1),
                "enableUSB": (U, 1),
                "enableSPI": (U, 1),
            },
        ),
        "refTp": (U, 1),
        "reserved1": (U, 1),
        "end_01": (U, 4),
        "end_02": (U, 4),
        "end_03": (U, 4),
    },
    "CFG-USB": {
        "vendorID": (U, 2),
        "productID": (U, 2),
        "reserved0": (U, 2),
        "reserved1": (U, 2),
        "powerConsumption": (U, 2),
        "flags_bit": (
            2,
            {
                "reEnum": (U, 1),
                "powerMode": (U, 1),
            },
        ),
        "vendorString": (C, 32),
        "productString": (C, 32),
        "serialNumber": (C, 32),
    },
    "CFG-VALGET": {
        "version": (U, 1),
        "layer": (U, 1),
        "position": (U, 2),
        "data_grp": (_VARIABLE, {"cfgData": (U, 1)}),  # repeating group
    },
    # ********************************************************************
    # External Sensor Fusion Messages: i.e. External Sensor Measurements and Status Information.
    # Messages in the ESF class are used to output external sensor fusion information from the receiver.
    "ESF-ALG": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "flags_bit": (
            1,
            {
                "autoMntAlgOn": (U, 1),
                "status": (U, 3),
            },
        ),
        "error_bit": (
            1,
            {
                "tiltAlgError": (U, 1),
                "yawAlgError": (U, 1),
                "angleError": (U, 1),
            },
        ),
        "reserved0": (U, 1),
        "yaw": (U, 4, E1_N2),
        "pitch": (I, 2, E1_N2),
        "roll": (I, 2, E1_N2),
    },
    "ESF-CAL": {
        "sTtag": (U, 4),
        "version": (U, 1),
        "reserved0": (U, 3),
        "reserved1": (U, 4),
        "data_grp": (  # variable by size repeating group
            _VARIABLE,
            {
                "data_bit": (
                    4,  # TODO check
                    {
                        "dataField": (X, 24),  # (U, 24) in spec but should be (X, 24)
                        "dataType": (U, 6),
                    },
                ),
            },
        ),
    },
    "ESF-INS": {
        "flags_bit": (
            4,
            {
                "version": (U, 8),
                "xAngRateValid": (U, 1),
                "yAngRateValid": (U, 1),
                "zAngRateValid": (U, 1),
                "xAccelValid": (U, 1),
                "yAccelValid": (U, 1),
                "zAccelValid": (U, 1),
            },
        ),
        "reserved0": (U, 4),
        "iTOW": (U, 4),
        "xAngRate": (I, 4, E1_N3),
        "yAngRate": (I, 4, E1_N3),
        "zAngRate": (I, 4, E1_N3),
        "xAccel": (I, 4, E1_N2),
        "yAccel": (I, 4, E1_N2),
        "zAccel": (I, 4, E1_N2),
    },
    # if calibTtagValid = 1; last dataField = calibTtag, numMeas = num of dataFields excluding calibTtag
    "ESF-MEAS": {
        "timeTag": (U, 4),
        "flags_bit": (
            2,
            {
                "timeMarkSent": (U, 2),
                "timeMarkEdge": (U, 1),
                "calibTtagValid": (U, 1),
                "reserved0": (U, 7),
                "numMeas": (U, 5),
            },
        ),
        "id": (U, 2),
        "data_grp": (
            _VARIABLE,
            {  # repeating group * numMeas
                "data_bit": (
                    4,
                    {
                        "dataField": (X, 24),
                        "dataType": (U, 6),
                    },
                ),
            },
        ),
    },
    "ESF-RAW": {
        "reserved1": (U, 4),
        "data_grp": (
            _VARIABLE,
            {  # repeating group
                "data": (X, 4),
                "sTag": (X, 4),
            },
        ),
    },
    "ESF-STATUS": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "initStatus1_bit": (
            1,
            {
                "wtInitStatus": (U, 2),
                "mntAlgStatus": (U, 3),
                "insInitStatus": (U, 3),
            },
        ),
        "initStatus2_bit": (
            1,
            {
                "imuInitStatus": (U, 2),
            },
        ),
        "reserved0": (U, 5),
        "fusionMode": (U, 1),
        "reserved1": (U, 2),
        "numSens": (U, 1),
        "sens_grp": (
            "numSens",
            {  # repeating group * numSens
                "sensStatus1_bit": (
                    1,
                    {
                        "type": (U, 6),
                        "used": (U, 1),
                        "ready": (U, 1),
                    },
                ),
                "sensStatus2_bit": (
                    1,
                    {
                        "calibStatus": (U, 2),
                        "timeStatus": (U, 2),
                    },
                ),
                "freq": (U, 1),
                "faults_bit": (
                    1,
                    {
                        "badMeas": (U, 1),
                        "badTTag": (U, 1),
                        "missingMeas": (U, 1),
                        "noisyMeas": (U, 1),
                    },
                ),
            },
        ),
    },
    # ********************************************************************
    # High Rate Navigation Results Messages: i.e. High rate time, position, speed, heading.
    # Messages in the HNR class are used to output high rate navigation data for position, altitude,
    # velocity and their accuracies.
    "HNR-ATT": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "reserved1": (U, 3),
        "roll": (I, 4, E1_N5),
        "pitch": (I, 4, E1_N5),
        "heading": (I, 4, E1_N5),
        "accRoll": (U, 4, E1_N5),
        "accPitch": (U, 4, E1_N5),
        "accHeading": (U, 4, E1_N5),
    },
    "HNR-INS": {
        "flags_bit": (
            4,
            {
                "version": (U, 8),
                "xAngRateValid": (U, 1),
                "yAngRateValid": (U, 1),
                "zAngRateValid": (U, 1),
                "xAccelValid": (U, 1),
                "yAccelValid": (U, 1),
                "zAccelValid": (U, 1),
            },
        ),
        "reserved1": (U, 4),
        "iTOW": (U, 4),
        "xAngRate": (I, 4, E1_N3),
        "yAngRate": (I, 4, E1_N3),
        "zAngRate": (I, 4, E1_N3),
        "xAccel": (I, 4, E1_N2),
        "yAccel": (I, 4, E1_N2),
        "zAccel": (I, 4, E1_N2),
    },
    "HNR-PVT": {
        "iTOW": (U, 4),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "min": (U, 1),
        "second": (U, 1),
        "valid_bit": (
            1,
            {
                "validDate": (U, 1),
                "validTime": (U, 1),
                "fullyResolved": (U, 1),
            },
        ),
        "nano": (I, 4),
        "gpsFix": (U, 1),
        "flags_bit": (
            1,
            {
                "GPSfixOK": (U, 1),
                "DiffSoln": (U, 1),
                "WKNSET": (U, 1),
                "TOWSET": (U, 1),
                "headVehValid": (U, 1),
            },
        ),
        "reserved1": (U, 2),
        "lon": (I, 4, E1_N7),
        "lat": (I, 4, E1_N7),
        "height": (I, 4),
        "hMSL": (I, 4),
        "gSpeed": (I, 4),
        "speed": (I, 4),
        "headMot": (I, 4, E1_N5),
        "headVeh": (I, 4, E1_N5),
        "hAcc": (U, 4),
        "vAcc": (U, 4),
        "sAcc": (U, 4),
        "headAcc": (U, 4, E1_N5),
        "reserved2": (U, 4),
    },
    # ********************************************************************
    # Information Messages: i.e. Printf-Style Messages, with IDs such as Error, Warning, Notice.
    # Messages in the INF class are used to output strings in a printf style from the firmware or application code. All
    # INF messages have an associated type to indicate the kind of message.
    "INF-DEBUG": {"message": (CH, 0)},
    "INF-ERROR": {"message": (CH, 0)},
    "INF-NOTICE": {"message": (CH, 0)},
    "INF-TEST": {"message": (CH, 0)},
    "INF-WARNING": {"message": (CH, 0)},
    # ********************************************************************
    # Logging Messages: i.e. Log creation, deletion, info and retrieval.
    # Messages in the LOG class are used to configure and report status information of the logging feature.
    "LOG-BATCH": {
        "version": (U, 1),
        "contentValid_bit": (
            1,
            {
                "extraPvt": (U, 1),
                "extraOdo": (U, 1),
            },
        ),
        "msgCnt": (U, 2),
        "iTOW": (U, 4),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "min": (U, 1),
        "sec": (U, 1),
        "valid_bit": (
            1,
            {
                "validDate": (U, 1),
                "validTime": (U, 1),
            },
        ),
        "tAcc": (U, 4),
        "fracSec": (I, 4),
        "fixType": (U, 1),
        "flags_bit": (
            1,
            {
                "gnssFixOK": (U, 1),
                "diffSoln": (U, 1),
                "psmState": (U, 3),
            },
        ),
        "flags2": (X, 1),  # no definition for these bitflags
        "numSV": (U, 1),
        "lon": (I, 4, E1_N7),
        "lat": (I, 4, E1_N7),
        "height": (I, 4),
        "hMSL": (I, 4),
        "hAcc": (U, 4),
        "vAcc": (U, 4),
        "velN": (I, 4),
        "velE": (I, 4),
        "velD": (I, 4),
        "gSpeed": (I, 4),
        "headMot": (I, 4, E1_N5),
        "sAcc": (U, 4),
        "headAcc": (U, 4, E1_N5),
        "pDOP": (U, 2, E1_N2),
        "reserved0": (U, 2),
        "distance": (U, 4),
        "totalDistance": (U, 4),
        "distanceStd": (U, 4),
        "reserved1": (U, 4),
    },
    "LOG-FINDTIME": {
        "version": (U, 1),
        "type": (U, 1),
        "reserved0": (U, 2),
        "entryNumber": (U, 4),
    },
    "LOG-INFO": {
        "version": (U, 1),
        "reserved0": (U, 3),
        "filestoreCapacity": (U, 4),
        "reserved1": (U, 8),
        "currentMaxLogSize": (U, 4),
        "currentLogSize": (U, 4),
        "entryCount": (U, 4),
        "oldestYear": (U, 2),
        "oldestMonth": (U, 1),
        "oldestDay": (U, 1),
        "oldestHour": (U, 1),
        "oldestMinute": (U, 1),
        "oldestSecond": (U, 1),
        "reserved2": (U, 1),
        "newestYear": (U, 2),
        "newestMonth": (U, 1),
        "newestDay": (U, 1),
        "newestHour": (U, 1),
        "newestMinute": (U, 1),
        "newestSecond": (U, 1),
        "reserved3": (U, 1),
        "status_bit": (
            1,
            {
                "reserved5": (U, 3),
                "recording": (U, 1),
                "inactive": (U, 1),
                "circular": (U, 1),
            },
        ),
        "reserved4": (U, 3),
    },
    "LOG-RETRIEVEPOS": {
        "entryIndex": (U, 4),
        "lon": (I, 4, E1_N7),
        "lat": (I, 4, E1_N7),
        "hMSL": (I, 4),
        "hAcc": (U, 4),
        "gSpeed": (U, 4),
        "heading": (U, 4, E1_N5),
        "version": (U, 1),
        "fixType": (U, 1),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "minute": (U, 1),
        "second": (U, 1),
        "reserved0": (U, 1),
        "numSV": (U, 1),
        "reserved1": (U, 1),
    },
    "LOG-RETRIEVEPOSEXTRA": {
        "entryIndex": (U, 4),
        "version": (U, 1),
        "reserved0": (U, 1),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "minute": (U, 1),
        "second": (U, 1),
        "reserved1": (U, 3),
        "distance": (U, 4),
        "reserved2": (U, 12),
    },
    "LOG-RETRIEVESTRING": {
        "entryIndex": (U, 4),
        "version": (U, 1),
        "reserved0": (U, 1),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "minute": (U, 1),
        "second": (U, 1),
        "reserved1": (U, 1),
        "byteCount": (U, 2),
        "byte_grp": ("byteCount", {"bytes": (U, 1)}),  # repeating group * byteCount
    },
    # ********************************************************************
    # Multiple GNSS Assistance Messages: i.e. Assistance data for various GNSS.
    # Messages in the MGA class are used for GNSS aiding information from and to the receiver.
    "MGA-ACK-DATA0": {
        "type": (U, 1),
        "version": (U, 1),
        "infoCode": (U, 1),
        "msgId": (U, 1),
        "msgPayloadStart": (U, 4),
    },
    "MGA-NAK-DATA0": {
        "type": (U, 1),
        "version": (U, 1),
        "infoCode": (U, 1),
        "msgId": (U, 1),
        "msgPayloadStart": (U, 4),
    },
    "MGA-DBD": {
        "reserved1": (U, 12),
        "data_grp": (_VARIABLE, {"data": (U, 1)}),
    },  # repeating group
    "MGA-FLASH-ACK": {
        "type": (U, 1),
        "version": (U, 1),
        "ack": (U, 1),
        "reserved1": (U, 1),
        "sequence": (U, 2),
    },
    "MGA-SF-INI": {
        "type": (U, 1),
        "version": (U, 1),
        "nValA": (U, 1),
        "nValB": (U, 1),
        "age": (U, 2),
        "reserved0": (U, 90),
        "valA_grp": ("nValA", {"valA": (U, 8)}),  # repeating group nValA times
        "valB_grp": ("nValB", {"valB": (U, 8)}),  # repeating group nValB times
    },
    "MGA-SF-INI2": {
        "type": (U, 1),
        "version": (U, 1),
        "reserved0": (U, 462),
    },
    # ********************************************************************
    # Monitoring Messages: i.e. Communication Status, CPU Load, Stack Usage, Task Status.
    # Messages in the MON class are used to report the receiver status, such as CPU load, stack usage, I/O subsystem
    # statistics etc.
    "MON-COMMS": {
        "version": (U, 1),
        "nPorts": (U, 1),
        "txErrors_bit": (
            1,
            {
                "mem": (U, 1),
                "alloc": (U, 1),
                "outputPort": (U, 3),
            },
        ),
        "reserved0": (U, 1),
        "prot_grp": (
            4,
            {  # repeating group * 4
                "protIds": (U, 1),
            },
        ),
        "ports_grp": (
            "nPorts",
            {  # repeating group * nPorts
                "portId": (U, 2),
                "txPending": (U, 2),
                "txBytes": (U, 4),
                "txUsage": (U, 1),
                "txPeakUsage": (U, 1),
                "rxPending": (U, 2),
                "rxBytes": (U, 4),
                "rxUsage": (U, 1),
                "rxPeakUsage": (U, 1),
                "overrunErrs": (U, 2),
                "msg_grp": (
                    4,
                    {
                        "msgs": (U, 2),
                    },
                ),
                "reserved1": (U, 8),
                "skipped": (U, 4),
            },
        ),
    },
    "MON-GNSS": {
        "version": (U, 1),
        "supported_bit": (
            1,
            {
                "GPSSup": (U, 1),
                "GlonassSup": (U, 1),
                "BeidouSup": (U, 1),
                "GalileoSup": (U, 1),
            },
        ),
        "defaultGnss_bit": (
            1,
            {
                "GPSDef": (U, 1),
                "GlonassDef": (U, 1),
                "BeidouDef": (U, 1),
                "GalileoDef": (U, 1),
            },
        ),
        "enabled_bit": (
            1,
            {
                "GPSEna": (U, 1),
                "GlonassEna": (U, 1),
                "BeidouEna": (U, 1),
                "GalileoEna": (U, 1),
            },
        ),
        "simultaneous": (U, 1),
        "reserved0": (U, 3),
    },
    "MON-HW": {
        "pinSel": (X, 4),
        "pinBank": (X, 4),
        "pinDir": (X, 4),
        "pinVal": (X, 4),
        "noisePerMS": (U, 2),
        "agcCnt": (U, 2),
        "aStatus": (U, 1),
        "aPower": (U, 1),
        "flags_bit": (
            1,
            {
                "rtcCalib": (U, 1),
                "safeBoot": (U, 1),
                "jammingState": (U, 2),
                "xtalAbsent": (U, 1),
            },
        ),
        "reserved0": (U, 1),
        "usedMask": (X, 4),
        "VP_grp": (
            17,
            {
                "VP": (X, 1),
            },
        ),  # repeating group * 17
        "jamInd": (U, 1),
        "reserved1": (U, 2),
        "pinIrq": (X, 4),
        "pullH": (X, 4),
        "pullL": (X, 4),
    },
    "MON-HW2": {
        "ofsI": (I, 1),
        "magI": (U, 1),
        "ofsQ": (I, 1),
        "magQ": (U, 1),
        "cfgSource": (U, 1),
        "reserved0": (U, 3),
        "lowLevCfg": (U, 4),
        "reserved1": (U, 8),
        "postStatus": (U, 4),
        "reserved2": (U, 4),
    },
    "MON-HW3": {
        "version": (U, 1),
        "nPins": (U, 1),
        "flags_bit": (
            1,
            {
                "rtcCalib": (U, 1),
                "safeBoot": (U, 1),
                "xtalAbsent": (U, 1),
            },
        ),
        "hwVersion": (C, 10),
        "reserved0": (U, 9),
        "pin_grp": (  # repeating group * nPins
            "nPins",
            {
                "pinId": (U, 2),
                "pinMask_bit": (
                    2,
                    {
                        "periphPIO": (U, 1),
                        "pinBank": (U, 3),
                        "direction": (U, 1),
                        "pinValue": (U, 1),
                        "vpManager": (U, 1),
                        "pioIrq": (U, 1),
                        "pioPullHigh": (U, 1),
                        "pioPullLow": (U, 1),
                    },
                ),
                "VP": (U, 1),
                "reserved1": (U, 1),
            },
        ),
    },
    "MON-IO": {
        "rxBytes": (U, 4),
        "txBytes": (U, 4),
        "parityErrs": (U, 2),
        "framingErrs": (U, 2),
        "overrunErrs": (U, 2),
        "breakCond": (U, 2),
        "rxBusy": (U, 1),
        "txBusy": (U, 1),
        "reserved1": (U, 2),
    },
    "MON-MSGPP": {
        "msg1_grp": (
            8,
            {
                "msg1": (U, 2),
            },
        ),  # repeating group * 8
        "msg2_grp": (
            8,
            {
                "msg2": (U, 2),
            },
        ),  # repeating group * 8
        "msg3_grp": (
            8,
            {
                "msg3": (U, 2),
            },
        ),  # repeating group * 8
        "msg4_grp": (
            8,
            {
                "msg4": (U, 2),
            },
        ),  # repeating group * 8
        "msg5_grp": (
            8,
            {
                "msg5": (U, 2),
            },
        ),  # repeating group * 8
        "msg6_grp": (
            8,
            {
                "msg6": (U, 2),
            },
        ),  # repeating group * 8
        "skipped_grp": (
            6,
            {
                "skipped": (U, 4),
            },
        ),  # repeating group * 6
    },
    "MON-PATCH": {
        "version": (U, 2),
        "nEntries": (U, 2),
        "entry_grp": (  # repeating group * nEntries
            "nEntries",
            {
                "patchInfo_bit": (
                    4,
                    {
                        "activated": (U, 1),
                        "location": (U, 2),
                    },
                ),
                "comparatorNumber": (U, 4),
                "patchAddress": (U, 4),
                "patchData": (U, 4),
            },
        ),
    },
    "MON-PMP": {
        "version": (U, 1),  # 0x00 for this version
        "nEntries": (U, 1),
        "reserved0": (U, 2),
        "pmp_grp": (
            "nEntries",
            {
                "reserved1": (U, 4),
                "status_bit": (
                    4,
                    {
                        "locked": (U, 1),
                        "frameSync": (U, 1),
                    },
                ),
                "reserved2": (U, 8),
                "cno": (U, 1),
                "cnoFrac": (U, 1, P2_N8),
                "reserved3": (U, 2),
            },
        ),
    },
    "MON-PT2": {
        "version": (U, 1),
        "testMode": (U, 1),
        "numRfChn": (U, 1),
        "numSvSigDesc": (U, 1),
        "testRunTime": (U, 4),
        "clkDriftAid": (I, 4),
        "clkDriftTrk": (I, 4),
        "rtcFreq": (U, 4),
        "postStatus": (U, 4),
        "rfchan_grp": (
            "numRfChn",
            {
                "rfPga": (U, 1),
                "reserved0": (U, 27),
            },
        ),
        "svsig_grp": (
            "numSvSigDesc",
            {
                "gnssId": (U, 1),
                "svId": (U, 1),
                "sigId": (U, 1),
                "accsId": (U, 1),
                "cnoMin": (U, 2, P2_N8),
                "cnoMax": (U, 2, P2_N8),
                "reserved1": (U, 14),
                "carrPhDevMax": (U, 1, P2_N8),
                "signalInfo_bit": (
                    1,
                    {
                        "ifChnIdValid": (U, 1),
                        "ifChnId": (U, 3),
                    },
                ),
                "codeLockSuccess": (U, 1),
                "phaseLockSuccess": (U, 1),
                "minCodeLock": (U, 2),
                "maxCodeLock": (U, 2),
                "minPhaseLock": (U, 2),
                "maxPhaseLock": (U, 2),
                "reserved2": (U, 2),
            },
        ),
    },
    "MON-RF": {
        "version": (U, 1),
        "nBlocks": (U, 1),
        "recInf_bit": (
            1,
            {
                "msgSource": (U, 2),
            },
        ),
        "reserved0": (U, 1),
        "block_grp": (  # repeating group * nBlocks (24 bytes long)
            "nBlocks",
            {
                "blockId": (U, 1),
                "flags_bit": (
                    1,
                    {
                        "jammingState": (U, 2),
                    },
                ),
                "antStatus": (U, 1),
                "antPower": (U, 1),
                "postStatus": (U, 4),
                "reserved1": (U, 4),
                "noisePerMS": (U, 2),
                "agcCnt": (U, 2),
                "jamInd": (U, 1),  # aka cwSuppression
                "ofsI": (I, 1),
                "magI": (U, 1),
                "ofsQ": (I, 1),
                "magQ": (U, 1),
                "reserved2": (U, 3),
            },
        ),
    },
    "MON-RF-V0": {
        "version": (U, 1),
        "nBlocks": (U, 1),
        "recInf_bit": (  # marked as reserved in this version
            1,
            {
                "msgSource": (U, 2),
            },
        ),
        "reserved0": (U, 1),
        "block_grp": (  # repeating group * nBlocks (20 bytes long)
            "nBlocks",
            {
                "blockId": (U, 1),
                "antStatus": (U, 1),
                "antPower": (U, 1),
                "jamInd": (U, 1),  # aka cwSuppression
                "postStatus": (U, 4),
                "reserved1": (U, 4),
                "noisePerMS": (U, 2),
                "agcCnt": (U, 2),
                "ofsI": (I, 1),
                "magI": (U, 1),
                "ofsQ": (I, 1),
                "magQ": (U, 1),
            },
        ),
    },
    "MON-RXBUF": {
        "pending_grp": (
            6,
            {
                "pending": (U, 2),
            },
        ),  # repeating group * 6
        "usage_grp": (
            6,
            {
                "usage": (U, 1),
            },
        ),  # repeating group * 6
        "peakUsage_grp": (
            6,
            {
                "peakUsage": (U, 1),
            },
        ),  # repeating group * 6
    },
    "MON-RXR": {
        "flags_bit": (
            1,
            {
                "awake": (U, 1),
            },
        ),
    },
    "MON-SMGR": {
        "version": (U, 1),
        "reserved1": (U, 3),
        "iTOW": (U, 4),
        "intOsc_bit": (
            2,
            {
                "intOscState": (U, 4),
                "intOscCalib": (U, 1),
                "intOscDisc": (U, 1),
            },
        ),
        "extOsc_bit": (
            2,
            {
                "extOscState": (U, 4),
                "extOscCalib": (U, 1),
                "extOscDisc": (U, 1),
            },
        ),
        "discSrc": (U, 1),
        "gnss_bit": (
            1,
            {
                "gnssAvail": (U, 1),
            },
        ),
        "extInt0_bit": (
            1,
            {
                "extInt0Avail": (U, 1),
                "extInt0Type": (U, 1),
                "extInt0FeedBack": (U, 1),
            },
        ),
        "extInt1_bit": (
            1,
            {
                "extInt1Avail": (U, 1),
                "extInt1Type": (U, 1),
                "extInt1FeedBack": (U, 1),
            },
        ),
    },
    "MON-SPAN": {
        "version": (U, 1),
        "numRfBlocks": (U, 1),
        "recInf_bit": (
            1,
            {
                "msgSource": (U, 2),
            },
        ),
        "reserved0": (U, 1),
        "rfblock_grp": (  # repeating group * numRfBlocks
            "numRfBlocks",
            {
                "spectrum": (A, 256),  # parsed as array of 256 integers
                "span": (U, 4),
                "res": (U, 4),
                "center": (U, 4),
                "pga": (U, 1),
                "reserved1": (U, 3),
            },
        ),
    },
    "MON-SPT": {
        "version": (U, 1),
        "numSensor": (U, 1),
        "numRes": (U, 1),
        "reserved0": (U, 1),
        "sensor_grp": (  # repeating group * numSensor
            "numSensor",
            {
                "sensorId": (U, 1),
                "drvVer": (X, 1),
                "testState": (U, 1),
                "drvFileName": (U, 1),
            },
        ),
        "res_grp": (  # repeating group * numRes
            "numRes",
            {
                "sensorIdRes": (U, 2),
                "sensorType": (U, 2),
                "resType": (U, 2),
                "reserved1": (U, 2),
                "value": (I, 4),
            },
        ),
    },
    "MON-SYS": {
        "msgVer": (U, 1),
        "bootType": (U, 1),
        "cpuLoad": (U, 1),
        "cpuLoadMax": (U, 1),
        "memUsage": (U, 1),
        "memUsageMax": (U, 1),
        "ioUsage": (U, 1),
        "ioUsageMax": (U, 1),
        "runTime": (U, 4),
        "noticeCount": (U, 2),
        "warnCount": (U, 2),
        "errorCount": (U, 2),
        "tempValue": (I, 1),
        "reserved0": (U, 5),
    },
    "MON-TXBUF": {
        "pending_grp": (  # repeating group * 6
            6,
            {
                "pending": (U, 2),
            },
        ),
        "usage_grp": (  # repeating group * 6
            6,
            {
                "usage": (U, 1),
            },
        ),
        "peakUsage_grp": (  # repeating group * 6
            6,
            {
                "peakUsage": (U, 1),
            },
        ),
        "tUsage": (U, 1),
        "tPeakUsage": (U, 1),
        "errors_bit": (
            1,
            {
                "limit": (U, 6),
                "lem": (U, 1),
                "alloc": (U, 1),
            },
        ),
        "reserved0": (U, 1),
    },
    "MON-VER": {
        "swVersion": (C, 30),
        "hwVersion": (C, 10),
        "ext_grp": (_VARIABLE, {"extension": (C, 30)}),  # repeating group
    },
    # ********************************************************************
    # Navigation Results Messages: i.e. Position, Speed, Time, Acceleration, Heading, DOP, SVs used.
    # Messages in the NAV class are used to output navigation data such as position, altitude and velocity in a
    # number of formats. Additionally, status flags and accuracy figures are output. The messages are generated with
    # the configured navigation/measurement rate.
    "NAV-AOPSTATUS-L": {  # long 20 version for M6
        "iTOW": (U, 4),
        "config": (U, 1),
        "status": (U, 1),
        "reserved0": (U, 1),
        "reserved1": (U, 1),
        "avail": (U, 4),
        "reserved2": (U, 4),
        "reserved3": (U, 4),
    },
    "NAV-AOPSTATUS": {  # short 16 version for M8
        "iTOW": (U, 4),
        "aopCfg": (U, 1),
        "status": (U, 1),
        "reserved1": (U, 10),
    },
    "NAV-ATT": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "reserved0": (U, 3),
        "roll": (I, 4, E1_N5),
        "pitch": (I, 4, E1_N5),
        "heading": (I, 4, E1_N5),
        "accRoll": (U, 4, E1_N5),
        "accPitch": (U, 4, E1_N5),
        "accHeading": (U, 4, E1_N5),
    },
    "NAV-CLOCK": {
        "iTOW": (U, 4),
        "clkB": (I, 4),
        "clkD": (I, 4),
        "tAcc": (U, 4),
        "fAcc": (U, 4),
    },
    "NAV-COV": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "posCovValid": (U, 1),
        "velCovValid": (U, 1),
        "reserved0": (U, 9),
        "posCovNN": (R, 4),
        "posCovNE": (R, 4),
        "posCovND": (R, 4),
        "posCovEE": (R, 4),
        "posCovED": (R, 4),
        "posCovDD": (R, 4),
        "velCovNN": (R, 4),
        "velCovNE": (R, 4),
        "velCovND": (R, 4),
        "velCovEE": (R, 4),
        "velCovED": (R, 4),
        "velCovDD": (R, 4),
    },
    "NAV-DAHEADINGHP": {
        "version": (
            U,
            1,
        ),  # 0x01 this was is the version implemented on pre-production (X, 2)0D
        "reserved0": (U, 3),
        "iTOW": (U, 4),
        "relPosN": (I, 4),  # cm
        "relPosE": (I, 4),
        "relPosD": (I, 4),
        "relPosLength": (I, 4),
        "relPosHeading": (I, 4, E1_N5),
        "reserved1": (U, 4),
        "_HPrelPosN": (I, 1, E1_N2),  # added to relPOSN
        "_HPrelPosE": (I, 1, E1_N2),  # added to relPOSE
        "_HPrelPosD": (I, 1, E1_N2),  # added to relPOSD
        "_HPrelPosLength": (I, 1, E1_N2),  # added to relPOSLength
        "accN": (U, 4, E1_N1),
        "accE": (U, 4, E1_N1),
        "accD": (U, 4, E1_N1),
        "accLength": (U, 4, E1_N1),
        "accHeading": (U, 4, E1_N5),
        "reserved2": (U, 4),
        "flags_bit": (
            4,
            {
                "gnssFixOK": (U, 1),
                "diffSoln": (U, 1),
                "relPosValid": (U, 1),
                "carrSoln": (U, 2),
                "isMoving": (U, 1),
                "refPosMiss": (U, 1),
                "refObsMiss": (U, 1),
                "relPosHeadingValid": (U, 1),
                "relPosNormalized": (U, 1),
            },
        ),
    },
    "NAV-DAHEADING": {
        "version": (U, 1),  # 0x02
        "reserved0": (U, 3),
        "iTOW": (U, 4),
        "relPosN": (I, 4),  # mm
        "relPosE": (I, 4),
        "relPosD": (I, 4),
        "relPosLength": (I, 4),
        "relPosHeading": (I, 4, E1_N5),
        "reserved1": (U, 4),
        "accN": (U, 4),  # mm
        "accE": (U, 4),
        "accD": (U, 4),
        "accLength": (U, 4),
        "accHeading": (U, 4, E1_N5),
        "reserved2": (U, 4),
        "flags_bit": (
            4,
            {
                "gnssFixOK": (U, 1),
                "diffSoln": (U, 1),
                "relPosValid": (U, 1),
                "carrSoln": (U, 2),
                "reserved3": (U, 1),
                "relPosHeadingValid": (U, 1),
            },
        ),
    },
    "NAV-DGPS": {
        "iTOW": (U, 4),
        "age": (I, 4),
        "baseId": (I, 2),
        "baseHealth": (I, 2),
        "numCh": (U, 1),
        "status": (U, 1),
        "reserved1": (U, 2),
        "channel_grp": (  # repeating group * numCh
            "numCh",
            {
                "svid": (U, 1),
                "flags_bit": (
                    1,
                    {
                        "channel": (U, 4),
                        "dgpsUsed": (U, 1),
                    },
                ),
                "ageC": (U, 2),
                "prc": (R, 4),
                "prrc": (R, 4),
            },
        ),
    },
    "NAV-DOP": {
        "iTOW": (U, 4),
        "gDOP": (U, 2, E1_N2),
        "pDOP": (U, 2, E1_N2),
        "tDOP": (U, 2, E1_N2),
        "vDOP": (U, 2, E1_N2),
        "hDOP": (U, 2, E1_N2),
        "nDOP": (U, 2, E1_N2),
        "eDOP": (U, 2, E1_N2),
    },
    "NAV-EELL": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "reserved0": (U, 1),
        "errEllipseOrient": (U, 2, E1_N2),
        "errEllipseMajor": (U, 4),
        "errEllipseMinor": (U, 4),
    },
    "NAV-EKFSTATUS": {
        "pulses": (I, 4),
        "period": (I, 4),
        "gyroMean": (U, 4, E1_N2),
        "temperature": (I, 2, P2_N8),
        "direction": (I, 1),
        "calibStatus_bit": (
            1,
            {
                "calibTacho": (U, 2),
                "calibGyro": (U, 2),
                "calibGyroB": (U, 2),
            },
        ),
        "pulseScale": (I, 4, E1_N5),
        "gyroBias": (I, 4, E1_N5),
        "gyroScale": (I, 4, E1_N5),
        "accPulseScale": (I, 4, E1_N4),
        "accGyroBias": (I, 4, E1_N4),
        "accGyroScale": (I, 4, E1_N4),
        "measUsed_bit": (
            1,
            {
                "pulse": (U, 1),
                "dir": (U, 1),
                "gyro": (U, 1),
                "temp": (U, 1),
                "pos": (U, 1),
                "vel": (U, 1),
                "errGyro": (U, 1),
                "errPulse": (U, 1),
            },
        ),
        "reserved2": (U, 1),
    },
    "NAV-EOE": {"iTOW": (U, 4)},
    "NAV-GEOFENCE": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "status": (U, 1),
        "numFences": (U, 1),
        "combState": (U, 1),
        "fence_grp": (  # repeating group * numFences
            "numFences",
            {"state": (U, 1), "id": (U, 1)},
        ),
    },
    "NAV-HPPOSECEF": {
        "version": (U, 1),
        "reserved0": (U, 3),
        "iTOW": (U, 4),
        "ecefX": (I, 4),  # cm
        "ecefY": (I, 4),  # cm
        "ecefZ": (I, 4),  # cm
        "_HPecefX": (I, 1, E1_N2),  # added to ecefX
        "_HPecefY": (I, 1, E1_N2),  # added to ecefY
        "_HPecefZ": (I, 1, E1_N2),  # added to ecefZ
        "flags_bit": (
            1,
            {
                "invalidEcef": (U, 1),
            },
        ),
        "pAcc": (U, 4, E1_N1),
    },
    "NAV-HPPOSLLH": {
        "version": (U, 1),
        "reserved0": (U, 2),
        "flags_bit": (
            1,
            {
                "invalidLlh": (U, 1),
            },
        ),
        "iTOW": (U, 4),
        "lon": (I, 4, E1_N7),
        "lat": (I, 4, E1_N7),
        "height": (I, 4),  # mm
        "hMSL": (I, 4),  # mm
        "_HPlon": (I, 1, E1_N9),  # added to lon
        "_HPlat": (I, 1, E1_N9),  # added to lat
        "_HPheight": (I, 1, E1_N1),  # added to height
        "_HPhMSL": (I, 1, E1_N1),  # added to hMSL
        "hAcc": (U, 4, E1_N1),
        "vAcc": (U, 4, E1_N1),
    },
    "NAV-NMI": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "reserved1": (U, 4),
        "gpsNmiFlags_bit": (
            1,
            {
                "wnoCheckedGPS": (U, 1),
                "wnoInvalidGPS": (U, 1),
                "UTCORefCheckedGPS": (U, 1),
                "UTCORefInvalidGPS": (U, 1),
            },
        ),
        "gpsLsFlags_bit": (
            1,
            {
                "lsValGPS": (U, 1),
                "dnRangeGPS": (U, 1),
                "totRangeGPS": (U, 1),
                "lsEventGPS": (U, 1),
                "recNowGPS": (U, 1),
            },
        ),
        "galNmiFlags_bit": (
            1,
            {
                "wnoCheckedGAL": (U, 1),
                "wnoInvalidGAL": (U, 1),
            },
        ),
        "galLsFlags_bit": (
            1,
            {
                "lsValGAL": (U, 1),
                "dnRangeGAL": (U, 1),
                "totRangeGAL": (U, 1),
                "lsEventGAL": (U, 1),
                "recNowGAL": (U, 1),
            },
        ),
        "bdsNmiFlags_bit": (
            1,
            {
                "wnoCheckedBDS": (U, 1),
                "wnoInvalidBDS": (U, 1),
            },
        ),
        "bdsLsFlags_bit": (
            1,
            {
                "lsValBDS": (U, 1),
                "dnRangeBDS": (U, 1),
                "totRangeBDS": (U, 1),
                "lsEventBDS": (U, 1),
                "recNowBDS": (U, 1),
            },
        ),
        "gloNmiFlags_bit": (
            1,
            {
                "wnoCheckedGLO": (U, 1),
                "wnoInvalidGLO": (U, 1),
            },
        ),
    },
    "NAV-ODO": {
        "version": (U, 1),
        "reserved0": (U, 3),
        "iTOW": (U, 4),
        "distance": (U, 4),
        "totalDistance": (U, 4),
        "distanceStd": (U, 4),
    },
    "NAV-ORB": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "numSv": (U, 1),
        "reserved0": (U, 2),
        "sv_grp": (  # repeating group * numSv
            "numSv",
            {
                "gnssId": (U, 1),
                "svId": (U, 1),
                "svFlag_bit": (
                    1,
                    {
                        "health": (U, 2),
                        "visibility": (U, 2),
                    },
                ),
                "eph_bit": (
                    1,
                    {
                        "ephUsability": (U, 5),
                        "ephSource": (U, 3),
                    },
                ),
                "alm_bit": (
                    1,
                    {
                        "almUsability": (U, 5),
                        "almSource": (U, 3),
                    },
                ),
                "otherOrb_bit": (
                    1,
                    {
                        "anoAopUsability": (U, 5),
                        "type": (U, 3),
                    },
                ),
            },
        ),
    },
    "NAV-PL": {
        "version": (U, 1),
        "tmirCoeff": (U, 1),
        "tmirExp": (I, 1),
        "plPosValid": (U, 1),
        "plPosFrame": (U, 1),
        "plVelValid": (U, 1),
        "plVelFrame": (U, 1),
        "plTimeValid": (U, 1),
        "reserved": (U, 4),
        "iTOW": (U, 4),
        "plPos1": (U, 4),
        "plPos2": (U, 4),
        "plPos3": (U, 4),
        "plVel1": (U, 4),
        "plVel2": (U, 4),
        "plVel3": (U, 4),
        "plPosHorizOrient": (U, 2),
        "plVelHorizOrient": (U, 2),
        "plTime": (U, 4),
        "reserved2": (U, 4),
    },
    "NAV-POSECEF": {
        "iTOW": (U, 4),
        "ecefX": (I, 4),
        "ecefY": (I, 4),
        "ecefZ": (I, 4),
        "pAcc": (U, 4),
    },
    "NAV-POSLLH": {
        "iTOW": (U, 4),
        "lon": (I, 4, E1_N7),
        "lat": (I, 4, E1_N7),
        "height": (I, 4),
        "hMSL": (I, 4),
        "hAcc": (U, 4),
        "vAcc": (U, 4),
    },
    "NAV-PVAT": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "valid_bit": (
            1,
            {
                "validDate": (U, 1),
                "validTime": (U, 1),
                "fullyResolved": (U, 1),
                "validMag": (U, 1),
            },
        ),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "min": (U, 1),
        "sec": (U, 1),
        "reserved0": (U, 1),
        "reserved1": (U, 2),
        "tAcc": (U, 4),
        "nano": (I, 4),
        "fixType": (U, 1),
        "flags_bit": (
            1,
            {
                "gnssFixOK": (U, 1),
                "diffSoln": (U, 1),
                "reserved4": (U, 1),
                "vehRollValid": (U, 1),
                "vehPitchValid": (U, 1),
                "vehHeadingValid": (U, 1),
                "carrSoln": (U, 2),
            },
        ),
        "flags2_bit": (
            1,
            {
                "reserved5": (U, 5),
                "confirmedAvai": (U, 1),
                "confirmedDate": (U, 1),
                "confirmedTime": (U, 1),
            },
        ),
        "numSV": (U, 1),
        "lon": (I, 4, E1_N7),
        "lat": (I, 4, E1_N7),
        "height": (I, 4),
        "hMSL": (I, 4),
        "hAcc": (U, 4),
        "vAcc": (U, 4),
        "velN": (I, 4),
        "velE": (I, 4),
        "velD": (I, 4),
        "gSpeed": (I, 4),
        "sAcc": (U, 4),
        "vehRoll": (I, 4, E1_N5),
        "vehPitch": (I, 4, E1_N5),
        "vehHeading": (I, 4, E1_N5),
        "motHeading": (I, 4, E1_N5),
        "accRoll": (U, 2, E1_N2),
        "accPitch": (U, 2, E1_N2),
        "accHeading": (U, 2, E1_N2),
        "magDec": (I, 2, E1_N2),
        "magAcc": (U, 2, E1_N2),
        "errEllipseOrient": (U, 2, E1_N2),
        "errEllipseMajor": (U, 4),
        "errEllipseMinor": (U, 4),
        "reserved2": (U, 4),
        "reserved3": (U, 4),
    },
    "NAV-PVT": {
        "iTOW": (U, 4),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "min": (U, 1),
        "second": (U, 1),
        "valid_bit": (
            1,
            {
                "validDate": (U, 1),
                "validTime": (U, 1),
                "fullyResolved": (U, 1),
                "validMag": (U, 1),
            },
        ),
        "tAcc": (U, 4),
        "nano": (I, 4),
        "fixType": (U, 1),
        "flags_bit": (
            1,
            {
                "gnssFixOk": (U, 1),
                "diffSoln": (U, 1),
                "psmState": (U, 3),
                "headVehValid": (U, 1),
                "carrSoln": (U, 2),
            },
        ),
        "flags2_bit": (
            1,
            {
                "reserved": (U, 5),
                "confirmedAvai": (U, 1),
                "confirmedDate": (U, 1),
                "confirmedTime": (U, 1),
            },
        ),
        "numSV": (U, 1),
        "lon": (I, 4, E1_N7),
        "lat": (I, 4, E1_N7),
        "height": (I, 4),
        "hMSL": (I, 4),
        "hAcc": (U, 4),
        "vAcc": (U, 4),
        "velN": (I, 4),
        "velE": (I, 4),
        "velD": (I, 4),
        "gSpeed": (I, 4),
        "headMot": (I, 4, E1_N5),
        "sAcc": (U, 4),
        "headAcc": (U, 4, E1_N5),
        "pDOP": (U, 2, E1_N2),
        "flags3_bit": (
            2,
            {
                "invalidLlh": (U, 1),
                "lastCorrectionAge": (U, 4),
                "reserved1": (U, 8),
                "authTime": (U, 1),
                "nmaFixStatus": (U, 1),
            },
        ),
        "reserved0": (
            U,
            4,
        ),  # NB this is incorrectly stated as (U,5) in older documentation
        "headVeh": (I, 4, E1_N5),
        "magDec": (I, 2, E1_N2),
        "magAcc": (U, 2, E1_N2),
    },
    "NAV-RELPOSNED-V0": {
        "version": (U, 1),  # 0x00
        "reserved1": (U, 1),
        "refStationID": (U, 2),
        "iTOW": (U, 4),
        "relPosN": (I, 4),  # cm
        "relPosE": (I, 4),
        "relPosD": (I, 4),
        "_HPrelPosN": (I, 1, E1_N2),  # added to relPosN
        "_HPrelPosE": (I, 1, E1_N2),  # added to relPosE
        "_HPrelPosD": (I, 1, E1_N2),  # added to relPosD
        "reserved2": (U, 1),
        "accN": (U, 4, E1_N1),
        "accE": (U, 4, E1_N1),
        "accD": (U, 4, E1_N1),
        "flags_bit": (
            4,
            {
                "gnssFixOK": (U, 1),
                "diffSoln": (U, 1),
                "relPosValid": (U, 1),
                "carrSoln": (U, 2),
                "isMoving": (U, 1),
                "refPosMiss": (U, 1),
                "refObsMiss": (U, 1),
                "relPosHeadingValid": (U, 1),
                "relPosNormalized": (U, 1),
            },
        ),
    },
    "NAV-RELPOSNED": {
        "version": (U, 1),  # 0x01
        "reserved0": (U, 1),
        "refStationID": (U, 2),
        "iTOW": (U, 4),
        "relPosN": (I, 4),  # cm
        "relPosE": (I, 4),
        "relPosD": (I, 4),
        "relPosLength": (I, 4),
        "relPosHeading": (I, 4, E1_N5),
        "reserved1": (U, 4),
        "_HPrelPosN": (I, 1, E1_N2),  # added to relPosN
        "_HPrelPosE": (I, 1, E1_N2),  # added to relPosE
        "_HPrelPosD": (I, 1, E1_N2),  # added to relPosD
        "_HPrelPosLength": (I, 1, E1_N2),  # added to relPosLength
        "accN": (U, 4, E1_N1),
        "accE": (U, 4, E1_N1),
        "accD": (U, 4, E1_N1),
        "accLength": (U, 4, E1_N1),
        "accHeading": (U, 4, E1_N5),
        "reserved2": (U, 4),
        "flags_bit": (
            4,
            {
                "gnssFixOK": (U, 1),
                "diffSoln": (U, 1),
                "relPosValid": (U, 1),
                "carrSoln": (U, 2),
                "isMoving": (U, 1),
                "refPosMiss": (U, 1),
                "refObsMiss": (U, 1),
                "relPosHeadingValid": (U, 1),
                "relPosNormalized": (U, 1),
            },
        ),
    },
    "NAV-SAT": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "numSvs": (U, 1),
        "reserved0": (U, 2),
        "sv_grp": (  # repeating group * numSvs
            "numSvs",
            {
                "gnssId": (U, 1),
                "svId": (U, 1),
                "cno": (U, 1),
                "elev": (I, 1),
                "azim": (I, 2),
                "prRes": (I, 2, E1_N1),
                "flags_bit": (
                    4,
                    {
                        "qualityInd": (U, 3),
                        "svUsed": (U, 1),
                        "health": (U, 2),
                        "diffCorr": (U, 1),
                        "smoothed": (U, 1),
                        "orbitSource": (U, 3),
                        "ephAvail": (U, 1),
                        "almAvail": (U, 1),
                        "anoAvail": (U, 1),
                        "aopAvail": (U, 1),
                        "reserved13": (U, 1),
                        "sbasCorrUsed": (U, 1),
                        "rtcmCorrUsed": (U, 1),
                        "slasCorrUsed": (U, 1),
                        "spartnCorrUsed": (U, 1),
                        "prCorrUsed": (U, 1),
                        "crCorrUsed": (U, 1),
                        "doCorrUsed": (U, 1),
                        "clasCorrUsed": (U, 1),
                        "lppCorrUsed": (U, 1),
                        "hasCorrUsed": (U, 1),
                    },
                ),
            },
        ),
    },
    "NAV-SBAS": {
        "iTOW": (U, 4),
        "geo": (U, 1),
        "mode": (U, 1),
        "sys": (I, 1),
        "service_bit": (
            1,
            {
                "Ranging": (U, 1),
                "Corrections": (U, 1),
                "Integrity": (U, 1),
                "Testmode": (U, 1),
                "Bad": (U, 1),
            },
        ),
        "cnt": (U, 1),
        "statusFlags_bit": (
            1,
            {
                "integrityUsed": (U, 2),
            },
        ),
        "reserved1": (U, 2),
        "channel_grp": (  # repeating group * cnt
            "cnt",
            {
                "svid": (U, 1),
                "flags": (U, 1),
                "udre": (U, 1),
                "svSys": (U, 1),
                "svService": (U, 1),
                "reserved2": (U, 1),
                "prc": (I, 2),
                "reserved3": (U, 2),
                "ic": (I, 2),
            },
        ),
    },
    "NAV-SBASX": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "mode": (U, 1),
        "usedProvider": (U, 1),
        "usedSvId": (U, 1),
        "usedService_bit": (
            1,
            {
                "ranging": (U, 1),
                "corrections": (U, 1),
                "integrity": (U, 1),
                "testmode": (U, 1),
                "bad": (U, 1),
            },
        ),
        "cntGeo": (U, 1),
        "statusFlags_bit": (
            1,
            {
                "integrityUsed": (U, 2),
            },
        ),
        "reserved0": (U, 1),
        "channel_grp": (  # repeating group * cntGeo
            "cntGeo",
            {
                "geoProvider": (U, 1),
                "geoSvId": (U, 1),
                "service_bit": (
                    1,
                    {
                        "geoRanging": (U, 1),
                        "geoCorrections": (U, 1),
                        "geoIntegrity": (U, 1),
                        "geoTestmode": (U, 1),
                        "geoBad": (U, 1),
                    },
                ),
            },
        ),
        "reserved1": (U, 1),
    },
    "NAV-SIG": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "numSigs": (U, 1),
        "reserved0": (U, 2),
        "sig_grp": (
            "numSigs",
            {  # repeating group * numSigs
                "gnssId": (U, 1),
                "svId": (U, 1),
                "sigId": (U, 1),
                "freqId": (U, 1),
                "prRes": (I, 2, E1_N1),
                "cno": (U, 1),
                "qualityInd": (U, 1),
                "corrSource": (U, 1),
                "ionoModel": (U, 1),
                "sigFlags_bit": (
                    2,
                    {
                        "health": (U, 2),
                        "prSmoothed": (U, 1),
                        "prUsed": (U, 1),
                        "crUsed": (U, 1),
                        "doUsed": (U, 1),
                        "prCorrUsed": (U, 1),
                        "crCorrUsed": (U, 1),
                        "doCorrUsed": (U, 1),
                        "authStatus": (U, 1),
                    },
                ),
                "reserved1": (U, 4),
            },
        ),
    },
    "NAV-SLAS": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "reserved0": (U, 3),
        "gmsLon": (I, 4, E1_N3),
        "gmsLat": (I, 4, E1_N3),
        "gmsCode": (U, 1),
        "qzssSvId": (U, 1),
        "serviceFlags_bit": (
            1,
            {
                "gmsAvailable": (U, 1),
                "qzssSvAvailable": (U, 1),
                "testMode": (U, 1),
            },
        ),
        "cnt": (U, 1),
        "cnt_grp": (  # repeating group * cnt
            "cnt",
            {
                "gnssID": (U, 1),
                "svId": (U, 1),
                "reserved1": (U, 1),
                "reserved2": (U, 3),
                "prc": (I, 2),
            },
        ),
    },
    "NAV-SOL": {
        "iTOW": (U, 4),
        "fTOW": (I, 4),
        "week": (I, 2),
        "gpsFix": (U, 1),
        "flags_bit": (
            1,
            {
                "gpsfixOK": (U, 1),
                "diffSoln": (U, 1),
                "wknSet": (U, 1),
                "towSet": (U, 1),
            },
        ),
        "ecefX": (I, 4),
        "ecefY": (I, 4),
        "ecefZ": (I, 4),
        "pAcc": (U, 4),
        "ecefVX": (I, 4),
        "ecefVY": (I, 4),
        "ecefVZ": (I, 4),
        "sAcc": (U, 4),
        "pDOP": (U, 2, E1_N2),
        "reserved1": (U, 1),
        "numSV": (U, 1),
        "reserved2": (U, 4),
    },
    "NAV-STATUS": {
        "iTOW": (U, 4),
        "gpsFix": (U, 1),
        "flags_bit": (
            1,
            {
                "gpsFixOk": (U, 1),
                "diffSoln": (U, 1),
                "wknSet": (U, 1),
                "towSet": (U, 1),
            },
        ),
        "fixStat_bit": (
            1,
            {
                "diffCorr": (U, 1),
                "carrSolnValid": (U, 1),
                "reserved0": (U, 4),
                "mapMatching": (U, 2),
            },
        ),
        "flags2_bit": (
            1,
            {
                "psmState": (U, 2),
                "reserved1": (U, 1),
                "spoofDetState": (U, 2),
                "reserved2": (U, 1),
                "carrSoln": (U, 2),
            },
        ),
        "ttff": (U, 4),
        "msss": (U, 4),
    },
    "NAV-SVIN": {
        "version": (U, 1),
        "reserved1": (U, 3),
        "iTOW": (U, 4),
        "dur": (U, 4),
        "meanX": (I, 4),
        "meanY": (I, 4),
        "meanZ": (I, 4),
        "meanXHP": (I, 1),
        "meanYHP": (I, 1),
        "meanZHP": (I, 1),
        "reserved2": (U, 1),
        "meanAcc": (U, 4),
        "obs": (U, 4),
        "valid": (U, 1),
        "active": (U, 1),
        "reserved3": (U, 2),
    },
    "NAV-SVINFO": {  # deprecated - use NAV-SAT
        "iTOW": (U, 4),
        "numCh": (U, 1),
        "globalFlags_bit": (
            1,
            {
                "chipGen": (U, 3),
            },
        ),
        "reserved1": (U, 2),
        "channel_grp": (
            "numCh",
            {  # repeating group * numCh
                "chn": (U, 1),
                "svid": (U, 1),
                "flags_bit": (
                    1,
                    {
                        "svUsed": (U, 1),
                        "diffCorr": (U, 1),
                        "orbitAvail": (U, 1),
                        "orbitEph": (U, 1),
                        "unhealthy": (U, 1),
                        "orbitAlm": (U, 1),
                        "orbitAop": (U, 1),
                        "smoothed": (U, 1),
                    },
                ),
                "quality_bit": (
                    1,
                    {
                        "qualityInd": (U, 4),
                    },
                ),
                "cno": (U, 1),
                "elev": (I, 1),
                "azim": (I, 2),
                "prRes": (I, 4),
            },
        ),
    },
    "NAV-TIMEBDS": {
        "iTOW": (U, 4),
        "SOW": (U, 4),
        "fSOW": (I, 4),
        "week": (I, 2),
        "leapS": (I, 1),
        "valid_bit": (
            1,
            {
                "sowValid": (U, 1),
                "weekValid": (U, 1),
                "leapSValid": (U, 1),
            },
        ),
        "tAcc": (U, 4),
    },
    "NAV-TIMEGAL": {
        "iTOW": (U, 4),
        "galTow": (U, 4),
        "fGalTow": (I, 4),
        "galWno": (I, 2),
        "leapS": (I, 1),
        "valid_bit": (
            1,
            {
                "galTowValid": (U, 1),
                "galWnoValid": (U, 1),
                "leapSValid": (U, 1),
            },
        ),
        "tAcc": (U, 4),
    },
    "NAV-TIMEGLO": {
        "iTOW": (U, 4),
        "TOD": (U, 4),
        "fTOD": (I, 4),
        "Nt": (U, 2),
        "N4": (U, 1),
        "valid_bit": (
            1,
            {
                "todValid": (U, 1),
                "dateValid": (U, 1),
            },
        ),
        "tAcc": (U, 4),
    },
    "NAV-TIMEGPS": {
        "iTOW": (U, 4),
        "fTOW": (I, 4),
        "week": (I, 2),
        "leapS": (I, 1),
        "valid_bit": (
            1,
            {
                "towValid": (U, 1),
                "weekValid": (U, 1),
                "leapSValid": (U, 1),
            },
        ),
        "tAcc": (U, 4),
    },
    "NAV-TIMELS": {
        "iTOW": (U, 4),
        "version": (U, 1),
        "reserved0": (U, 3),
        "srcOfCurrLs": (U, 1),
        "currLs": (I, 1),
        "srcOfLsChange": (U, 1),
        "lsChange": (I, 1),
        "timeToLsEvent": (I, 4),
        "dateOfLsGpsWn": (U, 2),
        "dateOfLsGpsDn": (U, 2),
        "reserved1": (U, 3),
        "valid_bit": (
            1,
            {
                "validCurrLs": (U, 1),
                "validTimeToLsEvent": (U, 1),
            },
        ),
    },
    "NAV-TIMENAVIC": {
        "iTOW": (U, 4),
        "NavICTow": (U, 4),
        "fNavICTow": (I, 4),
        "NavICWno": (I, 2),
        "leapS": (I, 1),
        "valid_bit": (
            1,
            {
                "NavICTowValid": (U, 1),
                "NavICWnoValid": (U, 1),
                "leapSValid": (U, 1),
            },
        ),
        "tAcc": (U, 4),
    },
    "NAV-TIMEQZSS": {
        "iTOW": (U, 4),
        "qzssTow": (U, 4),
        "fQzssTow": (I, 4),
        "qzssWno": (I, 2),
        "leapS": (I, 1),
        "valid_bit": (
            1,
            {
                "qzssTowValid": (U, 1),
                "qzssWnoValid": (U, 1),
                "leapSValid": (U, 1),
            },
        ),
        "tAcc": (U, 4),
    },
    "NAV-TIMETRUSTED": {
        "version": (U, 1),
        "refSys": (U, 1),
        "validFlags_bit": (
            1,
            {
                "trustedTimeValid": (U, 1),
                "deltaTimeValid": (U, 1),
            },
        ),
        "reserved0": (U, 1),
        "iTOW": (U, 4),
        "iniWho": (U, 2),
        "propWho": (U, 2),
        "iniTow": (U, 4),
        "propTow": (U, 4),
        "iniTAcc": (U, 4),
        "propTAcc": (U, 4),
        "deltaS": (I, 4),
        "deltaMs": (I, 4),
        "reserved1": (U, 4),
    },
    "NAV-TIMEUTC": {
        "iTOW": (U, 4),
        "tAcc": (U, 4),
        "nano": (I, 4),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "min": (U, 1),
        "sec": (U, 1),
        "validflags_bit": (
            1,
            {
                "validTOW": (U, 1),
                "validWKN": (U, 1),
                "validUTC": (U, 1),
                "authStatus": (U, 1),
                "utcStandard": (U, 4),
            },
        ),
    },
    "NAV-VELECEF": {
        "iTOW": (U, 4),
        "ecefVX": (I, 4),
        "ecefVY": (I, 4),
        "ecefVZ": (I, 4),
        "sAcc": (U, 4),
    },
    "NAV-VELNED": {
        "iTOW": (U, 4),
        "velN": (I, 4),
        "velE": (I, 4),
        "velD": (I, 4),
        "speed": (U, 4),
        "gSpeed": (U, 4),
        "heading": (I, 4, E1_N5),
        "sAcc": (U, 4),
        "cAcc": (U, 4, E1_N5),
    },
    # ********************************************************************
    #
    # NAV2 payloads are identical to NAV and are cross-referenced in
    # UBX_PAYLOADS_GET_NAV2 below.
    #
    # ********************************************************************
    # Receiver Manager Messages: i.e. Satellite Status, RTC Status.
    # Messages in the RXM class are used to output status and result data from the Receiver Manager. The output
    # rate is not bound to the navigation/measurement rate and messages can also be generated on events.
    "RXM-ALM": {
        "svid": (U, 4),
        "week": (U, 4),
        "dwrd_grp": (
            8,
            {
                "dwrd": (U, 4),
            },
        ),
    },
    "RXM-COR": {
        "version": (U, 1),
        "ebno": (U, 1, 0.125),
        "reserved0": (U, 2),
        "statusInfo_bit": (
            4,
            {
                "protocol": (U, 5),
                "errStatus": (U, 2),
                "msgUsed": (U, 2),
                "correctionId": (U, 16),
                "msgTypeValid": (U, 1),
                "msgSubTypeValid": (U, 1),
                "msgInputHandle": (U, 1),
                "msgEncrypted": (U, 2),
                "msgDecrypted": (U, 2),
            },
        ),
        "msgType": (U, 2),
        "msgSubType": (U, 2),
    },
    "RXM-EPH": {
        "svid": (U, 4),
        "how": (U, 4),
        "sf_grp": (
            8,
            {
                "sf1d": (U, 4),
                "sf2d": (U, 4),
                "sf3d": (U, 4),
            },
        ),
    },
    "RXM-IMES": {
        "numTx": (U, 1),
        "version": (U, 1),
        "reserved1": (U, 2),
        "tx_grp": (
            "numTx",
            {  # repeating group * numTx
                "reserved2": (U, 1),
                "txId": (U, 1),
                "reserved3": (U, 3),
                "cno": (U, 1),
                "reserved4": (U, 2),
                "doppler": (I, 4, P2_N12),
                "position1_1_bit": (
                    4,
                    {
                        "pos1Floor": (U, 8),
                        "pos1Lat": (U, 23),  # signed, scaled 180 / 2^23
                    },
                ),
                "position1_2_bit": (
                    4,
                    {
                        "pos1Lon": (U, 24),  # signed, scaled 360 / 2^24
                        "pos1Valid": (U, 1),
                    },
                ),
                "position2_1_bit": (
                    4,
                    {
                        "pos2Floor": (U, 8),
                        "pos2Alt": (U, 12),
                        "pos2Acc": (U, 2),
                        "pos2Valid": (U, 1),
                    },
                ),
                "lat": (I, 4, 180 * P2_N24),
                "lon": (I, 4, 360 * P2_N32),
                "shortIdFrame_bit": (
                    4,
                    {
                        "shortId": (U, 12),
                        "shortValid": (U, 1),
                        "shortBoundary": (U, 1),
                    },
                ),
                "mediumIdLSB": (U, 4),
                "mediumId_2_bit": (
                    4,
                    {
                        "mediumIdMSB": (U, 1),
                        "mediumValid": (U, 1),
                        "mediumBoundary": (U, 1),
                    },
                ),
            },
        ),
    },
    "RXM-MEAS20": {
        "pay_grp": (
            _VARIABLE,
            {
                "payload": (U, 1),
            },
        )
    },
    "RXM-MEAS50": {
        "pay_grp": (
            _VARIABLE,
            {
                "payload": (U, 1),
            },
        )
    },
    "RXM-MEASC12": {
        "pay_grp": (
            _VARIABLE,
            {
                "payload": (U, 1),
            },
        )
    },
    "RXM-MEASD12": {
        "pay_grp": (
            _VARIABLE,
            {
                "payload": (U, 1),
            },
        )
    },
    "RXM-MEASX": {
        "version": (U, 1),
        "reserved0": (U, 3),
        "gpsTOW": (U, 4),
        "gloTOW": (U, 4),
        "bdsTOW": (U, 4),
        "reserved1": (U, 4),
        "qzssTOW": (U, 4),
        "gpsTOWacc": (U, 2, 0.0625),
        "gloTOWacc": (U, 2, 0.0625),
        "bdsTOWacc": (U, 2, 0.0625),
        "reserved2": (U, 2),
        "qzssTOWacc": (U, 2, 0.0625),
        "numSv": (U, 1),
        "flags_bit": (
            1,
            {
                "towSet": (U, 2),
            },
        ),
        "reserved3": (U, 8),
        "sv_grp": (
            "numSv",
            {  # repeating group * numSv
                "gnssId": (U, 1),
                "svId": (U, 1),
                "cNo": (U, 1),
                "mpathIndic": (U, 1),
                "dopplerMS": (I, 4, 0.04),
                "dopplerHz": (I, 4, 0.2),
                "wholeChips": (U, 2),
                "fracChips": (U, 2),
                "codePhase": (U, 4, P2_N21),
                "intCodePhase": (U, 1),
                "pseuRangeRMSErr": (U, 1),
                "reserved4": (U, 2),
            },
        ),
    },
    "RXM-PMP-V0": {
        "version": (U, 1),  # 0x00
        "reserved0": (U, 3),
        "timeTag": (U, 4),
        "uniqueWord1": (U, 4),
        "uniqueWord2": (U, 4),
        "serviceIdentifier": (U, 2),
        "spare": (U, 1),
        "uniqueWordBitErrors": (U, 1),
        "userData": (U, 504),
        "fecBits": (U, 2),
        "ebno": (U, 1, 0.125),
        "reserved1": (U, 1),
    },
    "RXM-PMP-V1": {
        "version": (U, 1),  # 0x01
        "reserved0": (U, 1),
        "numBytesUserData": (U, 2),
        "timeTag": (U, 4),
        "uniqueWord1": (U, 4),
        "uniqueWord2": (U, 4),
        "serviceIdentifier": (U, 2),
        "spare": (U, 1),
        "uniqueWordBitErrors": (U, 1),
        "fecBits": (U, 2),
        "ebno": (U, 1, 0.125),
        "reserved1": (U, 1),
        "userData": _PMPLEN,
    },
    "RXM-QZSSL6": {
        "version": (U, 1),
        "svId": (U, 1),
        "cno": (U, 2, P2_N8),
        "timeTag": (U, 4),
        "groupDelay": (U, 1),
        "bitErrCorr": (U, 1),
        "chInfo_bit": (
            2,
            {
                "reserved1": (U, 8),
                "chn": (U, 2),
                "msgName": (U, 1),
                "reserved2": (U, 1),
                "errStatus": (U, 2),
                "chName": (U, 2),
            },
        ),
        "reserved0": (U, 2),
        "msgBytes": (A, 250),  # parsed as (U,1)[250]
    },
    "RXM-RAW": {
        "iTOW": (I, 4),
        "week": (I, 2),
        "numSV": (U, 1),
        "reserved1": (U, 1),
        "sv_grp": (
            "numSV",
            {  # repeating group * numSV
                "cpMes": (R, 8),
                "prMes": (R, 8),
                "doMes": (R, 4),
                "sv": (U, 1),
                "mesQI": (I, 1),
                "cno": (I, 1),
                "lli": (U, 1),
            },
        ),
    },
    "RXM-RAWX": {
        "rcvTow": (R, 8),
        "week": (U, 2),
        "leapS": (I, 1),
        "numMeas": (U, 1),
        "recStat_bit": (
            1,
            {
                "leapSec": (U, 1),
                "clkReset": (U, 1),
                "reserved4": (U, 4),
                "msgSource": (U, 2),
            },
        ),
        "reserved1": (U, 3),
        "meas_grp": (
            "numMeas",
            {  # repeating group * numMeas
                "prMes": (R, 8),
                "cpMes": (R, 8),
                "doMes": (R, 4),
                "gnssId": (U, 1),
                "svId": (U, 1),
                "sigId": (U, 1),
                "freqId": (U, 1),
                "locktime": (U, 2),
                "cno": (U, 1),
                "prStdev_bit": (
                    1,  # scaling = 0.01*2^-n
                    {
                        "prStd": (U, 4),
                    },
                ),
                "cpStdev_bit": (
                    1,  # scaling = 0.004
                    {
                        "cpStd": (U, 4),
                    },
                ),
                "doStdev_bit": (
                    1,  # scaling = 0.002*2^n
                    {
                        "doStd": (U, 4),
                    },
                ),
                "trkStat_bit": (
                    1,
                    {
                        "prValid": (U, 1),
                        "cpValid": (U, 1),
                        "halfCyc": (U, 1),
                        "subHalfCyc": (U, 1),
                    },
                ),
                "reserved3": (U, 1),
            },
        ),
    },
    "RXM-RLM-S": {
        "version": (U, 1),  # 0x00
        "type": (U, 1),  # 0x01
        "svId": (U, 1),
        "reserved0": (U, 1),
        "beacon": (U, 8),
        "message": (U, 1),
        "params": (U, 2),
        "reserved1": (U, 1),
    },
    "RXM-RLM-L": {
        "version": (U, 1),  # 0x00
        "type": (U, 1),  # 0x02
        "svId": (U, 1),
        "reserved0": (U, 1),
        "beacon": (U, 8),
        "message": (U, 1),
        "params": (U, 12),
        "reserved1": (U, 3),
    },
    "RXM-RTCM": {
        "version": (U, 1),  # 0x02
        "flags_bit": (
            1,
            {
                "crcFailed": (U, 1),
                "msgUsed": (U, 2),
            },
        ),
        "subType": (U, 2),
        "refStation": (U, 2),
        "msgType": (U, 2),
    },
    "RXM-SFRB": {
        "chn": (U, 1),
        "svid": (U, 1),
        "dwrd_grp": (
            10,
            {
                "dwrd": (X, 4),
            },
        ),
    },
    "RXM-SFRBX": {
        "gnssId": (U, 1),
        "svId": (U, 1),
        "sigId": (U, 1),
        "freqId": (U, 1),
        "numWords": (U, 1),
        "chn": (U, 1),
        "version": (U, 1),
        "reserved0": (U, 1),
        "navdata_grp": ("numWords", {"dwrd": (U, 4)}),  # repeating group * numWords
    },
    "RXM-SPARTN": {
        "version": (U, 1),
        "flags_bit": (
            1,
            {
                "reserved1": (U, 1),
                "msgUsed": (U, 2),
            },
        ),
        "subType": (U, 2),
        "reserved0": (U, 2),
        "msgType": (U, 2),
    },
    "RXM-SPARTN-KEY": {
        "version": (U, 1),
        "numKeys": (U, 1),
        "reserved0": (U, 2),
        "key1_grp": (  # repeating group * numKeys
            "numKeys",
            {
                "encryptAlgorithm": (U, 1),  # according to UBX-22008160-R02
                "keyLengthBytes": (U, 1),
                "validFromWno": (U, 2),
                "validFromTow": (U, 4),
            },
        ),
        "key2_grp": (  # repeating group * (numKeys * keyLengthBytes)
            _VARIABLE,
            {
                "key": (U, 1),
            },
        ),
    },
    "RXM-SVSI": {
        "iTOW": (U, 4),
        "week": (I, 2),
        "numVis": (U, 1),
        "numSV": (U, 1),
        "sv_grp": (  # repeating group * numSv
            "numSV",
            {
                "svid": (U, 1),
                "svFlag_bit": (
                    1,
                    {
                        "ura": (U, 4),
                        "healthy": (U, 1),
                        "ephVal": (U, 1),
                        "almVal": (U, 1),
                        "notAvail": (U, 1),
                    },
                ),
                "azim": (I, 2),
                "elev": (I, 1),
                "age_bit": (
                    1,
                    {
                        "almAge": (U, 4),
                        "ephAge": (U, 4),
                    },
                ),
            },
        ),
    },
    "RXM-TM": {
        "version": (U, 1),
        "numMeas": (U, 1),
        "reserved0": (U, 2),
        "reserved1": (U, 4),
        "meas_grp": (
            "numMeas",
            {
                "edgeInfo_bit": (
                    4,
                    {
                        "channel": (U, 4),
                        "edgeType": (U, 1),
                    },
                ),
                "count": (U, 2),
                "wno": (U, 2),
                "towMs": (U, 4),
                "towSubMsR": (U, 4),
                "reserved2": (U, 4),
                "reserved3": (U, 4),
            },
        ),
    },
    # ********************************************************************
    # Security Feature Messages
    # Messages in the SEC class are used for security features of the receiver.
    "SEC-OSNMA": {
        "version": (U, 1),  # 0x02
        "nmaHeader_bit": (
            1,
            {
                "headerAuthStatus": (U, 1),
                "nmaStatus": (U, 2),
                "chainInForce": (U, 2),
                "CPKS": (U, 3),
            },
        ),
        "osnmaMonitoring_bit": (
            1,
            {
                "osnmaEnabled": (U, 1),
                "numSVs": (U, 5),
                "nmaHeaderUpdate": (U, 2),
            },
        ),
        "timeSyncReq_bit": (
            1,
            {
                "timSyncEnabled": (U, 1),
                "timSyncStatus": (U, 3),
                "timSyncReqDiff": (U, 4),  # (I, 4)
            },
        ),
        "reserved0": (U, 4),
        "dsmAuthentication_bit": (
            4,
            {
                "dsmAuthenticationStatus": (U, 6),
                "hashFunction": (U, 2),
                "macFunction": (U, 2),
                "pubKeyId": (U, 4),
                "macLookupTable": (U, 8),
                "keySize": (U, 4),
                "macSize": (U, 4),
                "fromNVS": (U, 1),
            },
        ),
        "teslaKey_bit": (
            4,
            {
                "teslaKeyAuthStatus": (U, 3),
                "wnSf": (U, 12),
                "towSf": (U, 15),
                "chainId": (U, 2),
            },
        ),
        "generalAndTiming_bit": (
            4,
            {
                "authSVs": (U, 6),
                "authNumTim": (U, 6),
                "timingAuthResult": (U, 2),
                "macAdkdType": (U, 1),
                "pubKeySrc": (U, 2),
                "merkleRootSrc": (U, 2),
                "merkleRootVal": (U, 1),
                "futureMerkleRootSrc": (U, 2),
                "futureMerkleRootVal": (U, 1),
                "pubKeyVal": (U, 1),
                "futurePubKeyVal": (U, 1),
                "futurePubKeySrc": (U, 2),
                "futurePubKeyId": (U, 4),
            },
        ),
        "authSV_grp": (
            "authSVs",  # repeating group * authSVs
            {
                "bitfield1_bit": (
                    2,
                    {
                        "IODE": (U, 10),
                        "authNum": (U, 5),
                        "authStatus": (U, 1),
                    },
                ),
                "svId": (U, 1),
                "reserved1": (U, 1),
            },
        ),
    },
    "SEC-SIG-V1": {
        "version": (U, 1),  # 0x01
        "reserved0": (U, 3),
        "jamFlags_bit": (
            1,
            {
                "jamDetEnabled": (U, 1),
                "jammingState": (U, 2),
            },
        ),
        "reserved1": (U, 3),
        "spfFlags_bit": (
            1,
            {
                "spfDetEnabled": (U, 1),
                "spoofingState": (U, 3),
            },
        ),
        "reserved2": (U, 3),
    },
    "SEC-SIG-V2": {
        "version": (U, 1),  # 0x02
        "sigSecFlags_bit": (
            1,
            {
                "jamDetEnabled": (U, 1),
                "jammingState": (U, 2),
                "spfDetEnabled": (U, 1),
                "spoofingState": (U, 3),
            },
        ),
        "reserved0": (U, 1),
        "jamNumCentFreqs": (U, 1),
        "famFreq_grp": (
            "jamNumCentFreqs",
            {
                "jamStateCentFreq_bit": (
                    4,
                    {
                        "centFreq": (U, 24),
                        "jammed": (U, 1),
                        "reserved1": (U, 7),
                    },
                ),
            },
        ),
    },
    "SEC-SIGLOG": {
        "version": (U, 1),  # 0x00
        "numEvents": (U, 1),
        "reserved0": (U, 6),
        "event_grp": (
            "numEvents",
            {
                "timeElapsed": (U, 4),
                "detectionType": (U, 1),
                "eventType": (U, 1),
                "reserved1": (U, 2),
            },
        ),
    },
    "SEC-SIGN": {
        "version": (U, 1),
        "reserved1": (U, 3),
        "classID": (U, 1),
        "messageID": (U, 1),
        "checksum": (U, 2),
        "hash": (U, 32),
    },
    "SEC-UNIQID": {"version": (U, 1), "reserved0": (U, 3), "uniqueId": (U, 5)},  # 0x01
    "SEC-UNIQID-V2": {
        "version": (U, 1),
        "reserved0": (U, 3),
        "uniqueId": (U, 6),
    },  # 0x02 for M10
    # ********************************************************************
    # Timing Messages: i.e. Time Pulse Output, Time Mark Results.
    # Messages in the TIM class are used to output timing information from the receiver, like Time Pulse and Time
    # Mark measurements.
    "TIM-DOSC": {"version": (U, 1), "reserved1": (U, 3), "value": (U, 4)},
    "TIM-FCHG": {
        "version": (U, 1),
        "reserved1": (U, 3),
        "iTOW": (U, 4),
        "intDeltaFreq": (I, 4, P2_N8),
        "intDeltaFreqU": (U, 4, P2_N8),
        "intRaw": (U, 4),
        "extDeltaFreq": (I, 4, P2_N8),
        "extDeltaFreqU": (U, 4, P2_N8),
        "extRaw": (U, 4),
    },
    "TIM-SMEAS": {
        "version": (U, 1),  # 0x00
        "numMeas": (U, 1),
        "reserved1": (U, 2),
        "iTOW": (U, 4),
        "reserved2": (U, 4),
        "meas_grp": (  # repeating group * numMeas
            "numMeas",
            {
                "sourceId": (U, 1),
                "flags_bit": (
                    1,
                    {
                        "freqValid": (U, 1),
                        "phaseValid": (U, 1),
                    },
                ),
                "phaseOffsetFrac": (I, 1, P2_N8),
                "phaseUncFrac": (U, 1, P2_N8),
                "phaseOffset": (I, 4),
                "phaseUnc": (U, 4),
                "reserved3": (U, 4),
                "freqOffset": (I, 4, P2_N8),
                "freqUnc": (U, 4, P2_N8),
            },
        ),
    },
    "TIM-SVIN": {
        "dur": (U, 4),
        "meanX": (I, 4),
        "meanY": (I, 4),
        "meanZ": (I, 4),
        "meanV": (U, 4),
        "obs": (U, 4),
        "valid": (U, 1),
        "active": (U, 1),
        "reserved1": (U, 2),
    },
    "TIM-TM2": {
        "ch": (U, 1),
        "flags_bit": (
            1,
            {
                "mode": (U, 1),
                "run": (U, 1),
                "newFallingEdge": (U, 1),
                "timeBase": (U, 2),
                "utc": (U, 1),
                "time": (U, 1),
                "newRisingEdge": (U, 1),
            },
        ),
        "count": (U, 2),
        "wnR": (U, 2),
        "wnF": (U, 2),
        "towMsR": (U, 4),
        "towSubMsR": (U, 4),
        "towMsF": (U, 4),
        "towSubMsF": (U, 4),
        "accEst": (U, 4),
    },
    "TIM-TOS": {
        "version": (U, 1),  # 0x00
        "gnssId": (U, 1),
        "reserved11": (U, 2),
        "flags_bit": (
            4,
            {
                "leapNow": (U, 1),
                "leapSoon": (U, 1),
                "leapPositive": (U, 1),
                "timeInLimit": (U, 1),
                "intOscInLimit": (U, 1),
                "extOscInLimit": (U, 1),
                "gnssTimeValid": (U, 1),
                "UTCTimeValid": (U, 1),
                "DiscSrc": (U, 3),
                "raim": (U, 1),
                "cohPulse": (U, 1),
                "lockedPulse": (U, 1),
            },
        ),
        "year": (U, 2),
        "month": (U, 1),
        "day": (U, 1),
        "hour": (U, 1),
        "minute": (U, 1),
        "second": (U, 1),
        "utcStandard": (U, 1),
        "utcOffset": (I, 4),
        "utcUncertainty": (U, 4),
        "week": (U, 4),
        "TOW": (U, 4),
        "gnssOffset": (I, 4),
        "gnssUncertainty": (U, 4),
        "intOscOffset": (I, 4, P2_N8),
        "intOscUncertainty": (U, 4, P2_N8),
        "extOscOffset": (I, 4, P2_N8),
        "extOscUncertainty": (U, 4, P2_N8),
    },
    "TIM-TP": {
        "towMS": (U, 4),
        "towSubMS": (U, 4, P2_N32),
        "qErr": (I, 4),
        "week": (U, 2),
        "flags_bit": (
            1,
            {
                "timeBase": (U, 1),
                "utc": (U, 1),
                "raim": (U, 2),
                "qErrInvalid": (U, 1),
                "TpNotLocked": (U, 1),  # deprecated bit flag
            },
        ),
        "refinfo_bit": (
            1,
            {
                "timeRefGnss": (U, 4),
                "utcStandard": (U, 4),
            },
        ),
    },
    "TIM-VCOCAL": {
        "type": (U, 1),
        "version": (U, 1),
        "oscId": (U, 1),
        "reserved1": (U, 3),
        "gainUncertainty": (U, 2, P2_N16),
        "gainVco": (I, 4, P2_N16),
    },
    "TIM-VRFY": {
        "itow": (I, 4),
        "frac": (I, 4),
        "deltaMs": (I, 4),
        "deltaNs": (I, 4),
        "wno": (U, 2),
        "flags_bit": (
            1,
            {
                "src": (U, 3),
            },
        ),
        "reserved1": (U, 1),
    },
    # ********************************************************************
    # Firmware Update Messages: i.e. Memory/Flash erase/write, Reboot, Flash identification, etc..
    # Messages in the UPD class are used to update the firmware and identify any attached flash device.
    "UPD-SOS": {  # System restored from backup
        "cmd": (U, 1),
        "reserved0": (U, 3),
        "response": (U, 1),
        "reserved1": (U, 3),
    },
    # ********************************************************************
    # UBX nominal payload definition, used as fallback where no documented
    # payload definition is available.
    "UBX-NOMINAL": {
        "data_grp": (
            _VARIABLE,
            {
                "data": (X, 1),
            },
        )
    },
    # ********************************************************************
    # Dummy message for error testing
    "FOO-BAR": {"spam": ("Z", 2), "eggs": ("Y", 1)},
}

# ********************************************************************
# Navigation 2 Messages: i.e. Position, Speed, Time, Acceleration, Heading, DOP, SVs used.
# The messages in the UBX-NAV2 class are used to output navigation results and data, such as
# position, altitude and velocity in a number of formats, and status flags and accuracy estimate
# figures, or satellite and signal information. The messages are generated with the configured
# navigation rate.
_UBX_PAYLOADS_GET_NAV2 = {
    "NAV2-CLOCK": UBX_PAYLOADS_GET["NAV-CLOCK"],
    "NAV2-COV": UBX_PAYLOADS_GET["NAV-COV"],
    "NAV2-DOP": UBX_PAYLOADS_GET["NAV-DOP"],
    "NAV2-EELL": UBX_PAYLOADS_GET["NAV-EELL"],
    "NAV2-EOE": UBX_PAYLOADS_GET["NAV-EOE"],
    "NAV2-ODO": UBX_PAYLOADS_GET["NAV-ODO"],
    "NAV2-POSECEF": UBX_PAYLOADS_GET["NAV-POSECEF"],
    "NAV2-POSLLH": UBX_PAYLOADS_GET["NAV-POSLLH"],
    "NAV2-PVAT": UBX_PAYLOADS_GET["NAV-PVAT"],
    "NAV2-PVT": UBX_PAYLOADS_GET["NAV-PVT"],
    "NAV2-SAT": UBX_PAYLOADS_GET["NAV-SAT"],
    "NAV2-SBAS": UBX_PAYLOADS_GET["NAV-SBAS"],
    "NAV2-SIG": UBX_PAYLOADS_GET["NAV-SIG"],
    "NAV2-SLAS": UBX_PAYLOADS_GET["NAV-SLAS"],
    "NAV2-STATUS": UBX_PAYLOADS_GET["NAV-STATUS"],
    "NAV2-SVIN": UBX_PAYLOADS_GET["NAV-SVIN"],
    "NAV2-TIMEBDS": UBX_PAYLOADS_GET["NAV-TIMEBDS"],
    "NAV2-TIMEGAL": UBX_PAYLOADS_GET["NAV-TIMEGAL"],
    "NAV2-TIMEGLO": UBX_PAYLOADS_GET["NAV-TIMEGLO"],
    "NAV2-TIMEGPS": UBX_PAYLOADS_GET["NAV-TIMEGPS"],
    "NAV2-TIMELS": UBX_PAYLOADS_GET["NAV-TIMELS"],
    "NAV2-TIMENAVIC": UBX_PAYLOADS_GET["NAV-TIMENAVIC"],
    "NAV2-TIMEQZSS": UBX_PAYLOADS_GET["NAV-TIMEQZSS"],
    "NAV2-TIMEUTC": UBX_PAYLOADS_GET["NAV-TIMEUTC"],
    "NAV2-VELECEF": UBX_PAYLOADS_GET["NAV-VELECEF"],
    "NAV2-VELNED": UBX_PAYLOADS_GET["NAV-VELNED"],
}

# Update main dictionary with NAV2 definitions
UBX_PAYLOADS_GET.update(_UBX_PAYLOADS_GET_NAV2)
