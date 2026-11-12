"""S415: the copy editor's post-step that strips quotes wrapping a pure Hebrew/Greek span."""

from src.agents.copy_editor import CopyEditor

strip = CopyEditor._strip_quotes_around_source_text


def test_a_closing_quote_and_the_next_opening_quote_are_not_a_pair():
    """Ps 86 (and ~120 sites in Pss 27-86): `"a"; X, "b"` became `"a; X, b"`, unreported."""
    for s in ('beginning with וְאַתָּה, "But You": וְאַתָּה אֲדֹ‑נָי קֵל־רַחוּם, "But You, O Lord."',
              'מְרֵעִים, "evildoers"; צָרַי, "my foes"; אֹיְבַי, "my enemies"',
              'הוֹשִׁיעֵנִי ("save me"), הַצִּילָה ("rescue")',
              'by "glory," מֶלֶךְ הַכָּבוֹד, "the King of glory," as'):
        assert strip(s) == (s, 0)


def test_quotes_wrapping_a_source_span_are_still_stripped():
    for s, out in (('as in "רָם וְנִשָּׂא" here', 'as in רָם וְנִשָּׂא here'),
                   ('as in “רָם וְנִשָּׂא.” here', 'as in רָם וְנִשָּׂא. here'),
                   ('(“רָם וְנִשָּׂא”), here', '(רָם וְנִשָּׂא), here'),
                   ('Greek "ἐπιεικής" softens', 'Greek ἐπιεικής softens')):
        assert strip(s) == (out, 1)


def test_abbreviation_marks_are_not_quotes():
    s = 'היא ג"כ מאתך, "hoping in You"'
    assert strip(s) == (s, 0)
