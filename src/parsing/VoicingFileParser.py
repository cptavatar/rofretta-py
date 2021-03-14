class VoicingFileParser():
    public
    static
    List < Voicing > parseFile(String
    file) {
        List < Voicing > voicings = Collections.EMPTY_LIST;

    try (Stream < String > lines = Files.lines(Paths.get(file), Charset.defaultCharset())) {
    voicings = lines.map(VoicingParser::
        trimAndFilterComments)
    .map(VoicingParser.createParser(Instrument.GUITAR_STANDARD))
        .filter(Optional::isPresent)
    .map(Optional::get)
    .collect(Collectors.toList());
    } catch(IOException
    ex) {
        logger.error("Error processing voicing file", ex);
    }

    return voicings;

}
