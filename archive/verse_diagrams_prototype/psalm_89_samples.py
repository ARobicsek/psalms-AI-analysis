# -*- coding: utf-8 -*-
"""Six sample figures in a copy of the finished Ps 89 guide; the guide's prose is not touched.
Markup: [1:shared] [2:shared] {different}; see verse_diagram.py."""
import sys
from pathlib import Path
import docx
sys.path.insert(0, str(Path(__file__).parent))
from verse_diagram import ROOT, insert_after
from src.utils.document_generator import export_pdf


def row(ref, label, who, *cells, columns=False):
    book, ch, v = ref
    return {'ref': ({'Ps': 'Psalms', 'Lam': 'Lamentations'}[book], ch, v), 'label': label, 'who': who,
            'cells': list(cells), 'columns': columns}


VOW = {'title': 'God’s vow, and the accusation', 'rows': [
    row(('Ps', 89, 35), 'v. 35', 'God’s vow', None,
        ('לֹא־[1:אֲחַלֵּל]', 'I will not [1:profane]'), ('[2:בְּרִיתִ]י', 'My [2:covenant]'),
        ('וּמוֹצָא שְׂפָתַי', 'and what My lips uttered'), ('לֹא אֲשַׁנֶּה', 'I will not change'), columns=True),
    'cross',
    row(('Ps', 89, 40), 'v. 40', 'the accusation',
        ('{נֵאַרְתָּה}', '{You repudiated}'), ('[2:בְּרִית] עַבְדֶּךָ', 'the [2:covenant] of Your servant'),
        ('[1:חִלַּלְ]תָּ', 'You [1:profaned]'), ('לָאָרֶץ', 'to the ground'), ('{נִזְרוֹ}', '{his crown}'), columns=True)]}

TEMPLE = {'title': 'The Temple’s two verbs, now used of the king', 'rows': [
    row(('Lam', 2, 7), 'Lam 2:7a', 'the Temple', ('[1:זָנַח]', '[1:cast off]'), ('אֲדֹנָי', 'the Lord'),
        ('{מִזְבְּחוֹ}', '{His altar}'), ('[2:נִאֵר]', 'He [2:repudiated]'), ('{מִקְדָּשׁוֹ}', '{His sanctuary}')),
    row(('Lam', 2, 7), ' ', '', ('הִסְגִּיר', 'He handed over'), ('בְּיַד־אוֹיֵב', 'into the enemy’s hand'),
        ('חוֹמֹת אַרְמְנוֹתֶיהָ', 'the walls of her palaces')),
    'gap',
    row(('Ps', 89, 39), 'Ps 89:39', 'the king', ('וְאַתָּה', 'Yet You'), ('[1:זָנַחְ]תָּ', 'You [1:cast off]'),
        ('וַתִּמְאָס', 'and spurned'), ('הִתְעַבַּרְתָּ', 'You raged'), ('עִם־{מְשִׁיחֶךָ}', 'at {Your anointed}')),
    row(('Ps', 89, 40), 'Ps 89:40', '', ('[2:נֵאַרְ]תָּה', 'You [2:repudiated]'),
        ('{בְּרִית עַבְדֶּךָ}', '{the covenant of Your servant}'), ('חִלַּלְתָּ', 'You profaned'),
        ('לָאָרֶץ', 'to the ground'), ('נִזְרוֹ', 'his crown'))]}

COSTUMES = {'title': 'Who wears the crown, and who wears the shame', 'rows': [
    row(('Ps', 132, 18), 'Ps 132:18', 'the promise', ('{אוֹיְבָיו}', '{his enemies}'), ('אַלְבִּישׁ', 'I will clothe'),
        ('[2:בֹּשֶׁת]', 'with [2:shame]'), ('וְ[3:עָלָיו]', 'but [3:upon him]'), ('יָצִיץ', 'shall gleam'),
        ('[1:נִזְרוֹ]', '[1:his crown]')),
    'gap',
    row(('Ps', 89, 40), 'Ps 89:40', 'the outcome', ('נֵאַרְתָּה', 'You repudiated'),
        ('בְּרִית עַבְדֶּךָ', 'the covenant of Your servant'), ('חִלַּלְתָּ', 'You profaned'),
        ('{לָאָרֶץ}', '{to the ground}'), ('[1:נִזְרוֹ]', '[1:his crown]')),
    row(('Ps', 89, 46), 'Ps 89:46', '', ('הִקְצַרְתָּ', 'You cut short'), ('יְמֵי עֲלוּמָיו', 'the days of his youth'),
        ('הֶעֱטִיתָ', 'You wrapped'), ('[3:עָלָיו]', '[3:upon him]'), ('[2:בּוּשָׁה]', '[2:shame]'), ('סֶלָה', 'Selah'))]}

FENCES = {'title': 'Two laments for the nation, and the lament for the king', 'rows': [
    row(('Ps', 80, 13), 'Ps 80:13', 'the vineyard', ('לָמָּה', 'Why'), ('[1:פָּרַצְתָּ]', '[1:have You breached]'),
        ('[1:גְדֵרֶ]{יהָ}', '{her} [1:fences]'), ('{וְאָרוּהָ}', 'so that they {pluck her}'),
        ('[2:כׇּל־עֹבְרֵי דָרֶךְ]', '[2:all who pass by the road]')),
    'gap',
    row(('Ps', 89, 41), 'Ps 89:41', 'the king', ('[1:פָּרַצְתָּ]', '[1:You have breached]'),
        ('כׇל־[1:גְּדֵרֹתָ]{יו}', 'all {his} [1:fences]'), ('שַׂמְתָּ', 'You have set'), ('מִבְצָרָיו', 'his strongholds'),
        ('מְחִתָּה', 'in ruin')),
    row(('Ps', 89, 42), 'Ps 89:42', '', ('{שַׁסֻּהוּ}', 'they {plunder him}'),
        ('[2:כׇּל־עֹבְרֵי דָרֶךְ]', '[2:all who pass by the road]'), ('[3:הָיָה]', '{he} [3:has become]'),
        ('[3:חֶרְפָּה]', '[3:a taunt]'), ('[3:לִשְׁכֵנָ]{יו}', '[3:to] {his} [3:neighbors]')),
    'gap',
    row(('Ps', 79, 4), 'Ps 79:4', 'the nation', ('[3:הָיִי]{נוּ}', '{we} [3:have become]'), ('[3:חֶרְפָּה]', '[3:a taunt]'),
        ('[3:לִשְׁכֵנֵ]{ינוּ}', '[3:to] {our} [3:neighbors]'), ('לַעַג וָקֶלֶס', 'scorn and derision'),
        ('לִסְבִיבוֹתֵינוּ', 'to those around us'))]}

MIRROR = {'title': 'The same couplet with its halves reversed', 'rows': [
    row(('Lam', 2, 17), 'Lam 2:17', 'Jerusalem', ('עָשָׂה יְהֹוָה', 'The LORD has done'), ('אֲשֶׁר זָמָם', 'what He purposed'),
        ('בִּצַּע אֶמְרָתוֹ', 'carried out His word'), ('אֲשֶׁר צִוָּה', 'which He commanded'),
        ('מִימֵי־קֶדֶם', 'from days of old'), ('הָרַס וְלֹא חָמָל', 'He tore down without pity')),
    row(('Lam', 2, 17), ' ', '', ('וַיְ[1:שַׂמַּח]', 'He made [1:rejoice]'), ('עָלַיִךְ', 'over you'), ('[1:אוֹיֵב]', '[1:the enemy]'),
        ('[2:הֵרִים]', 'He [2:exalted]'), ('{קֶרֶן}', '{the horn}'), ('[2:צָרָ]יִךְ', 'of your [2:adversaries]'), columns=True),
    'cross',
    row(('Ps', 89, 43), 'Ps 89:43', 'the king', ('[2:הֲרִימ]וֹתָ', 'You [2:exalted]'), ('{יְמִין}', '{the right hand}'),
        ('[2:צָרָ]יו', 'of his [2:adversaries]'), ('הִ[1:שְׂמַחְ]תָּ', 'You made [1:rejoice]'), ('כׇּל־', 'all'),
        ('[1:אוֹיְבָ]יו', 'his [1:enemies]'), columns=True)]}

THREAD = {'title': 'Whose right hand? One word through the psalm', 'rows': [
    row(('Ps', 89, 13), 'v. 13', '', ('צָפוֹן', 'North'), ('וְ[1:יָמִין]', 'and south (“[1:right]”)'),
        ('אַתָּה בְרָאתָם', 'You created them'), ('תָּבוֹר וְחֶרְמוֹן', 'Tabor and Hermon'), ('בְּשִׁמְךָ', 'in Your name'),
        ('יְרַנֵּנוּ', 'sing for joy')),
    row(('Ps', 89, 14), 'v. 14', 'God’s', ('לְךָ זְרוֹעַ', 'Yours is an arm'), ('עִם־גְּבוּרָה', 'with might'),
        ('תָּעֹז יָדְךָ', 'Your hand is strong'),
        ('[2:תָּרוּם]', '[2:is exalted]'), ('[1:יְמִינֶ]{ךָ}', '{Your} [1:right hand]')),
    row(('Ps', 89, 26), 'v. 26', 'David’s', ('וְשַׂמְתִּי בַיָּם', 'I will set upon the sea'), ('יָדוֹ', 'his hand'),
        ('וּבַנְּהָרוֹת', 'and upon the rivers'), ('[1:יְמִינ]{וֹ}', '{his} [1:right hand]')),
    row(('Ps', 89, 43), 'v. 43', 'the enemy’s', ('[2:הֲרִימ]וֹתָ', 'You [2:exalted]'), ('[1:יְמִין]', '[1:the right hand]'),
        ('{צָרָיו}', '{of his adversaries}'), ('הִשְׂמַחְתָּ', 'You made rejoice'), ('כׇּל־אוֹיְבָיו', 'all his enemies'))]}

if __name__ == '__main__':
    src = ROOT / 'Documents' / 'Psalm study guide' / 'Psalm 89.docx'
    out = Path(sys.argv[1]).resolve()
    d = docx.Document(src)
    insert_after(d, 'To avoid saying', VOW)
    insert_after(d, 'Look at the verb pair opening Lamentations 2:7', TEMPLE)
    insert_after(d, 'swaps the costumes', COSTUMES)
    insert_after(d, 'Our poet lifts both lines almost intact', FENCES)
    insert_after(d, 'He has made the enemy rejoice over you', MIRROR, start='Verse 43')
    insert_after(d, 'namely, the ancient covenant curses', THREAD)
    d.save(out)
    print(out, export_pdf(out))
