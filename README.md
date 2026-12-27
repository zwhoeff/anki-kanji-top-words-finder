# Kanji Top Nth Words Finder, modernized v2.0.1

Ranks vocabulary notes containing each kanji from the configured kanji deck, applies `Nth_Words_Top_N` tags, and records match counts in the kanji notes. The Tools menu action **Tag Kanji Top Nth Words (Preview)** displays proposed changes and asks permission before applying them.

## Install

Use Anki's add-on folder or the add-on installer, as appropriate. This ZIP contains the Python source at its root, intended to be extracted to a single add-on folder. Restart Anki. Configure it in **Tools > Add-ons > Config** before first use. **Back up your collection and test in a disposable Anki profile** before using the refactor on your live collection. Requires a recent Anki version with `aqt.operations.QueryOp`, `CollectionOp`, and `Collection.update_notes`; actual Anki runtime compatibility has not yet been verified.

## Search and ranking

* Kanji are extracted from the configured kanji field. A note may contain zero, one, or multiple kanji. Each distinct character is counted once per kanji note.
* Source notes are selected from the configured deck using `-is:suspended`, retaining the legacy eligibility rule. Be aware that card search terms in Anki can have card-level semantics, while the result is a note set.
* For each kanji, search vocabulary cards using `word_field:"*KANJI*" card:"card_type"` plus the optional raw `extra_search_param` query. Matching cards are deduplicated by **note ID**, then ranked.
* The first valid, nonnegative, finite number among the configured frequency fields is used. `sort_field` is required; `sort_field2` and `sort_field3` are optional and can be omitted, set to `null`, or left as empty strings (`""`). Only enabled fields are checked for existence on vocabulary notes. Source 1 is weighted 1x, source 2 is 2x, source 3 is 3x. This retains the legacy heuristic. Missing or invalid scores always rank last. Ties break by note ID.
* `Nth_Words_Top_1`, etc. mean **top N for at least one kanji**. A vocabulary note can legitimately receive multiple rank tags for different kanji. Ranking is per kanji, not global.
* With `clear_stale_tags: true` (default), previously used `Nth_Words_Top_N` tags are reconciled across the collection, including notes excluded from current searches. This is intentional but can remove manually assigned tags using that reserved prefix. Set false to retain previous tags, at the cost of stale rankings.
* On each kanji note, `word_count_field` stores the sum of unique matching vocabulary-note counts for the distinct characters on that note, plus an ISO 8601 local timestamp. Counts are updated only when their numeric value changes; running again with unchanged data makes no write.
* Count semantics are **distinct vocabulary notes per kanji**, rather than individual cards. This changes legacy behavior when a note has multiple cards. The timestamp and formatting also differ from the original script.

## Configuration

The included config keeps the older personal deck and field defaults as placeholders; customize them for your own collection. Required field names: `kanji_deck_name`, `kanji_deck_field`, `card_type`, `word_field`, `sort_field`, `sort_field2`, `sort_field3`, `word_count_field`, `word_limit` (1–1000), `extra_search_param`, `clear_stale_tags`, and `decending` (legacy misspelling). A newer optional `descending` boolean overrides `decending` if both are set. `extra_search_param` is intentionally passed as **Anki search syntax** and should be reviewed carefully.

## Safety, caveats and testing

The preview is read-only. A confirmed apply uses `CollectionOp` and one `col.update_notes()` call, allowing modern undo handling. The preview and apply run separately; if the collection changes between the two, the preview may no longer exactly match the apply result. Large collections may still require significant time because of per-kanji searches. The add-on has not been tested inside Anki in this build environment. For local pure-Python tests, run `python -m unittest discover -s tests -v` from the source directory. The tests use collection mocks and do not substitute for Anki integration testing.

## Attribution and license

Based on **Known Kanji Manager** by **Stewmat**, AnkiWeb ID `1463753931`, released in May 2020. Original code was modified by **Zachary Hoeffner** (previously `zdog291`) beginning in 2023; v2.0 is a substantial refactor in 2026. Original licensing notice was absent from the source archive, so the AGPLv3 basis uses AnkiWeb's default licensing terms. Read [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE) for details.

License: **GNU AGPL version 3 only (AGPL-3.0-only)**. No warranty.

To use only one frequency source, set `"sort_field2": ""` and `"sort_field3": ""` in the add-on configuration (or remove those keys). To use two sources, leave only `sort_field3` blank. The weighted fallback remains 1x, 2x, 3x by source position, even when an earlier optional source is disabled.


## GitHub publication and source install

The default `config.json` is intentionally a **generic example**, not a copy
of the maintainer's personal decks or note fields. Configure the deck and
fields before using this add-on. To build an installable `.ankiaddon`, run
`python scripts/build_ankiaddon.py` and install via Anki's Add-ons manager.
The example requires a `Recognition` card type and a `Frequency` field unless
you change the defaults. This is a community-maintained derivative, not an
official release by Stewmat.
