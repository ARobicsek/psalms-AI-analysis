# Verse diagrams: prototypes and removed designs (Session 424)

The live code is `src/agents/diagram_placer.py` and `src/utils/verse_diagrams.py`. Here:

- `verse_diagram.py`, `psalm_89_samples.py`, `test_rules.py`: the prototype the author judged, with six Ps 89 samples.
  Its connecting lines were dropped ("landed in the wrong place").
- `verse_diagrams_with_english.py`: the module when each diagram also had an English line. Kept because Hebrew only is a trial.
- `diagrams_inside_the_writer.patch`: the first pipeline build, in which the writer placed the diagrams. Removed because
  it changed the prose. The patch also holds the Session 423 edits to `writer_helper.py`, which are in the live code.
- `production_check.py OUT_DIR`: a $0 check, still in use. It sends the six samples through the live placing, DOCX and
  PDF code. Run it after any change to the drawing; it should print "6 of 6 used".
