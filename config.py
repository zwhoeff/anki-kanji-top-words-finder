"""Configuration parsing and early validation."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    deck: str
    kanji_field: str
    card_type: str
    word_field: str
    sort_fields: tuple[str, str, str]
    extra_query: str
    limit: int
    descending: bool
    count_field: str
    clear_stale_tags: bool

    @classmethod
    def from_dict(cls, c: dict) -> 'Settings':
        required = ('kanji_deck_name', 'kanji_deck_field', 'card_type', 'word_field',
                    'sort_field', 'word_count_field')
        for k in required:
            if not isinstance(c.get(k), str) or not c[k].strip():
                raise ValueError(f'Configuration key {k!r} requires a nonempty string.')
        for key in ('sort_field2', 'sort_field3'):
            if c.get(key, '') is not None and not isinstance(c.get(key, ''), str):
                raise ValueError(f'Configuration key {key!r} must be a string or null.')
        try:
            limit = int(c.get('word_limit', 1))
        except (ValueError, TypeError) as exc:
            raise ValueError('word_limit must be a positive integer.') from exc
        if limit < 1 or limit > 1000:
            raise ValueError('word_limit must be between 1 and 1000.')
        descending = c.get('descending', c.get('decending', False))
        if isinstance(descending, str):
            raise ValueError('descending must be a JSON boolean or 0/1.')
        return cls(c['kanji_deck_name'].strip(), c['kanji_deck_field'].strip(),
                   c['card_type'].strip(), c['word_field'].strip(),
                   (c['sort_field'].strip(), (c.get('sort_field2') or '').strip(),
                    (c.get('sort_field3') or '').strip()),
                   str(c.get('extra_search_param', '')).strip(), limit, bool(descending),
                   c['word_count_field'].strip(), bool(c.get('clear_stale_tags', True)))
