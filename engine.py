"""Collection reads, plan generation, and consolidated undoable writes."""
from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from .config import Settings
from .core import (Summary, TAG_PREFIX, extract_kanji, managed_tags,
                   order_notes, parse_frequency, quote_search, reconcile_tags)


@dataclass
class Plan:
    desired_tags: dict[int, set[str]]
    counts: dict[int, int]
    affected_ids: list[int]
    summary: Summary


def _require_field(note: Any, field: str, context: str) -> None:
    if field not in note:
        raise ValueError(f'Missing field {field!r} on {context} (note {note.id}).')


def build_plan(col: Any, settings: Settings) -> Plan:
    """READ ONLY: full computation completes before any write is attempted."""
    deck = col.decks.by_name(settings.deck)
    if deck is None:
        raise ValueError(f'Kanji deck not found: {settings.deck!r}')
    kanji_nids = sorted(set(col.find_notes(f'deck:{quote_search(settings.deck)} -is:suspended')))
    if not kanji_nids:
        raise ValueError('No eligible kanji notes in deck (after excluding suspended cards).')
    kanji_to_nids: dict[str, set[int]] = defaultdict(set)
    warnings: list[str] = []
    for nid in kanji_nids:
        note = col.get_note(nid)
        _require_field(note, settings.kanji_field, 'kanji deck')
        _require_field(note, settings.count_field, 'kanji deck')
        chars = extract_kanji(note[settings.kanji_field])
        if not chars:
            warnings.append(f'Kanji note {nid} has no recognizable kanji; count set to 0.')
        for char in chars:
            kanji_to_nids[char].add(nid)
    if not kanji_to_nids:
        raise ValueError('No valid kanji characters found in configured field.')

    desired: dict[int, set[str]] = defaultdict(set)
    scores: dict[int, float] = {}
    counts: dict[int, int] = defaultdict(int)
    vocab_ids: set[int] = set()
    # Searches are per character because Anki provides the proper field-aware
    # matching operator, including Japanese expression boundaries.
    for char, source_ids in sorted(kanji_to_nids.items()):
        query = (f'{settings.word_field}:{quote_search("*" + char + "*")} '
                 f'card:{quote_search(settings.card_type)}')
        if settings.extra_query:
            query += ' ' + settings.extra_query  # explicit user Anki syntax
        ids = col.find_cards(query)
        matched: set[int] = set()
        for cid in ids:
            note = col.get_card(cid).note()
            _require_field(note, settings.word_field, 'vocabulary card')
            if char not in note[settings.word_field]:
                continue
            for field in settings.sort_fields:
                if field:
                    _require_field(note, field, 'vocabulary card')
            matched.add(note.id)
            if note.id not in scores:
                scores[note.id] = parse_frequency((note[field] if field else '' for field in settings.sort_fields), settings.descending)
        for nid in source_ids:
            # For multiple kanji on a single kanji note, sum individual counts.
            counts[nid] += len(matched)
        vocab_ids.update(matched)
        for rank, nid in enumerate(order_notes(matched, scores, settings.descending)[:settings.limit], 1):
            desired[nid].add(f'{TAG_PREFIX}{rank}')

    # Include all previously managed notes to clean stale tags. This may remove
    # tags outside the current filtered vocabulary search: use preview first.
    old_managed = set(col.find_notes('tag:Nth_Words_Top_*')) if settings.clear_stale_tags else set()
    candidate_ids = set(desired) | old_managed | set(counts)
    adds = removes = field_changes = affected = 0
    for nid in sorted(candidate_ids):
        note = col.get_note(nid)
        old = managed_tags(note.tags) if settings.clear_stale_tags or nid in desired else set()
        new = desired.get(nid, set())
        adds += len(new - old)
        removes += len(old - new)
        changed_field = nid in counts and not str(note[settings.count_field]).split(' ', 1)[0] == str(counts[nid]).zfill(2)
        field_changes += int(changed_field)
        affected += int(bool(old != new or changed_field))
    summary = Summary(len(kanji_to_nids), len(kanji_nids), len(vocab_ids), adds, removes,
                      field_changes, affected, tuple(warnings[:10]))
    return Plan(dict(desired), dict(counts), sorted(candidate_ids), summary)


def apply_plan(col: Any, plan: Plan, settings: Settings):
    """Use one bulk update and one Anki undo entry; don't touch unchanged notes."""
    changed = []
    timestamp = datetime.now().astimezone().isoformat(timespec='seconds')
    for nid in plan.affected_ids:
        note = col.get_note(nid)
        desired = plan.desired_tags.get(nid, set())
        current = managed_tags(note.tags)
        if settings.clear_stale_tags:
            new_tags, tag_changed = reconcile_tags(note.tags, desired)
        else:
            new_tags, tag_changed = list(note.tags), False
            for tag in sorted(desired - current):
                new_tags.append(tag)
                tag_changed = True
        field_changed = False
        if nid in plan.counts:
            old_value = note[settings.count_field]
            new_count = str(plan.counts[nid]).zfill(2)
            if old_value.split(' ', 1)[0] != new_count:
                note[settings.count_field] = f'{new_count} {timestamp}'
                field_changed = True
        if tag_changed:
            note.tags = new_tags
        if tag_changed or field_changed:
            changed.append(note)
    if not changed:
        return None
    return col.update_notes(changed)
