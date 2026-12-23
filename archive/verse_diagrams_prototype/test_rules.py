# -*- coding: utf-8 -*-
"""The figure rules refuse what the author ruled out. python -m pytest archive/verse_diagrams_prototype/test_rules.py"""
import copy, pytest
import psalm_89_samples as S
from verse_diagram import validate

ALL = [S.VOW, S.TEMPLE, S.COSTUMES, S.FENCES, S.MIRROR, S.THREAD]


@pytest.mark.parametrize('fig', ALL, ids=lambda f: f['title'])
def test_samples_pass(fig):
    validate(fig)


def broken(fig, row, i, cell):
    f = copy.deepcopy(fig); f['rows'][row]['cells'][i] = cell
    return f


@pytest.mark.parametrize('fig, why', [
    (broken(S.COSTUMES, 0, 4, None), 'quoted whole'),                                     # a word left out
    (broken(S.COSTUMES, 0, 4, ('יָצִיק', 'x')), 'quoted whole'),                             # a wrong letter
    (broken(S.COSTUMES, 0, 3, ('וְ[1:עָלָיו]', 'but [1:upon him]')), 'no partner'),          # wrong colour
    (broken(S.COSTUMES, 3, 3, ('{עָלָיו}', '{upon him}')), 'no partner'),                   # its partner uncoloured
    (broken(S.TEMPLE, 0, 3, ('{נִאֵר}', '{repudiated}')), 'no partner'),
    (broken(S.FENCES, 0, 1, ('[1:פָּרַצְתָּ]', 'have You breached')), 'colours differ'),          # gloss not coloured
])
def test_refused(fig, why):
    with pytest.raises(ValueError, match=why):
        validate(fig)


def test_red_on_a_shared_word_is_refused():
    f = copy.deepcopy(S.COSTUMES)
    f['rows'][0]['cells'][3] = ('וְעָלָיו', 'but upon him')
    f['rows'][0]['cells'][5] = ('{נִזְרוֹ}', '{his crown}')
    f['rows'][2]['cells'][4] = ('נִזְרוֹ', 'his crown')
    f['rows'][3]['cells'][3] = ('עָלָיו', 'upon him')
    with pytest.raises(ValueError, match='is shared'):
        validate(f)
