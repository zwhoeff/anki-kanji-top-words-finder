# Changelog

## 2.0.1 - 2026-10-23
- `sort_field2` and `sort_field3` are optional: missing, null, and blank configurations disable those sources.
- Skip absent optional fields in vocabulary note validation and frequency parsing.
- Added regression tests for single-source and two-source configurations.

## 2.0.0 - 2026-10-23
- Full modular Python refactor: `core.py`, `config.py`, `engine.py` and Qt entrypoint.
- Modern Anki snake_case collection methods, background read-only preview and confirmed `CollectionOp` write.
- One bulk `update_notes` operation for undoable results.
- Fixed character-to-note mapping for multi-kanji fields; handle missing/duplicate characters.
- Deduplicate multiple cards of the same note; deterministic tie-breaking and safe numeric parsing.
- Reconcile stale ranking tags, including prior tags outside the current search, with opt-out configuration.
- Preserve independent rankings per kanji and all unrelated note tags.
- Show a preview with affected-note counts and summary warnings before mutation.
- Keep old config names and legacy 1x/2x/3x frequency weight convention.
- Write count plus timezone-aware ISO timestamp only when numeric count changes.
- Added isolated unit and mock collection tests. Runtime testing in Anki remains pending.

## Earlier history
- 2023-2026: Zachary Hoeffner adapted Stewmat's 2020 Known Kanji Manager to ranked vocabulary tagging and frequency fields.
- 2026-10: Original provenance verified by direct source comparison; notices and full AGPLv3 text included.
