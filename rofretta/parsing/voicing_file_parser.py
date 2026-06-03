import logging

import rofretta.core.instrument as Instrument
import rofretta.parsing.voicing_parser as VoicingParser

logger = logging.getLogger(__name__)


def parseFile(file):
    voicings = []

    try:
        f = open(file, "r")
        parser = VoicingParser.create_parser(Instrument.GUITAR_STANDARD)
        for line in f:
            line = VoicingParser.clean_line(line)
            if line is not None:
                voicing = parser(line)
                if voicing is not None:
                    voicings.append(voicing)

    except Exception as ex:
        logger.error("Error processing voicing file", ex)

    return voicings
