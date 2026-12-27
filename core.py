"""Pure ranking and reconciliation logic, independent of Anki."""
from __future__ import annotations
from dataclasses import dataclass
import math
import re
from typing import Iterable

TAG_PREFIX = 'Nth_Words_Top_'
RANK_TAG = re.compile(r'^Nth_Words_Top_\d+$', re.IGNORECASE)
KANJI = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0002ebef]')


def extract_kanji(text: str) -> tuple[str, ...]:
    return tuple(dict.fromkeys(KANJI.findall(text)))


def parse_frequency(values: Iterable[str], descending: bool = False) -> float:
    """First usable source has priority; retain legacy 1x/2x/3x weighting.

    Missing/invalid entries fall back to the next source. Missing overall
    ranks last in either direction.
    """
    for weight, raw in enumerate(values, 1):
        try:
            value = float(raw.strip())
            if math.isfinite(value) and value >= 0:
                return value * weight
        except (ValueError, AttributeError, TypeError):
            pass
    return -math.inf if descending else math.inf


def order_notes(note_ids: Iterable[int], scores: dict[int, float], descending: bool) -> list[int]:
    return sorted(set(note_ids), key=lambda nid: (
        not math.isfinite(scores[nid]),
        -scores[nid] if descending and math.isfinite(scores[nid]) else scores[nid],
        nid,
    ))


def managed_tags(tags: Iterable[str]) -> set[str]:
    return {tag for tag in tags if RANK_TAG.fullmatch(tag)}


def reconcile_tags(current: Iterable[str], desired: Iterable[str]) -> tuple[list[str], bool]:
    original = list(current)
    existing_managed = managed_tags(original)
    wanted = set(desired)
    remaining = [t for t in original if t not in existing_managed]
    updated = remaining + sorted(wanted, key=lambda t: (int(t.rsplit('_', 1)[1]), t))
    return updated, set(original) != set(updated)


def quote_search(value: str) -> str:
    """Quote a literal Anki search token (never raw query syntax)."""
    return '"' + value.replace('\\', '\\\\').replace('"', '\\"') + '"'


@dataclass(frozen=True)
class Summary:
    kanji: int
    kanji_notes: int
    vocabulary_notes: int
    tags_added: int
    tags_removed: int
    count_updates: int
    affected_notes: int
    warnings: tuple[str, ...]
