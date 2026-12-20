"""Every factual sentence of the guide is a check in examples.build()."""
from rubikguide import examples
from rubikguide.i18n import LANGUAGES, texts


def test_all_checks_pass():
    ex = examples.build(seed=11, samples=150)
    assert len(ex.checks) == 35


def test_every_check_is_translated():
    ex = examples.build(seed=12, samples=30)
    for lang in LANGUAGES:
        T = texts(lang)
        for key, params in ex.checks:
            assert T['checks'][key].format(**params)


def test_languages_have_the_same_keys():
    it, en = texts('it'), texts('en')
    assert set(it) == set(en)
    assert set(it['checks']) == set(en['checks'])
