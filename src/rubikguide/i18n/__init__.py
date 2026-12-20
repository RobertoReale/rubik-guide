from importlib import import_module

LANGUAGES = ('it', 'en')


def texts(lang: str) -> dict:
    if lang not in LANGUAGES:
        raise ValueError(f'unsupported language: {lang}')
    return import_module(f'.{lang}', __name__).T
