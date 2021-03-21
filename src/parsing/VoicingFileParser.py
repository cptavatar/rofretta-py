import logging
import parsing.VoicingParser as VoicingParser
import core.Instrument as Instrument

logger = logging.getLogger(__name__)


def parseFile(file):
    voicings = []

    try:
        f = open(file, "r")
        parser = VoicingParser.createParser(Instrument.GUITAR_STANDARD)
        for line in f:
            line = VoicingParser.trimAndFilterComments(line)
            if line is not None:
                voicing = parser(line)
                if voicing is not None:
                    voicings.append(voicing)

    except Exception as ex:
        logger.error("Error processing voicing file", ex);

    return voicings
