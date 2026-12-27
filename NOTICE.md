# Copyright, attribution, and upstream provenance

## Original author and work

**Known Kanji Manager**, by **Stewmat**, published May 24, 2020.
AnkiWeb: https://ankiweb.net/shared/info/1463753931
AnkiWeb add-on ID: `1463753931`

The original package provided for comparison (`KnownKanjiManager.zip`) contains `1463753931/__init__.py`, `config.json`, and `meta.json`. The original `__init__.py` has SHA-256 `3170ac12d8903594b884e8785c304b9718b4fae8b015b3798a4e62d51853ce35`. The provided copy has **no embedded copyright or license statement**.

The original and derivative share verbatim helper implementations (`isKanji`, `getUniqueKanji`, `summarizeNote`, `summarizeKanji`, `summarizeList`, `getDeckNotes`, `ignoreNote`, and `getConfig`) as well as structural similarities. Thus the derivative contains code from the original author, whose rights are reserved subject to the applicable license.

## Modification credits

**Zachary Hoeffner** (former GitHub username `zdog291`) modified the original program by 2023 and continued modifications through 2026. Earlier repository: https://github.com/zdog291/Kanji-Top-Nth-Words-Finder (may be unavailable).

These modifications replace kanji-based card suspension with word-frequency ranking, note tagging, matching-card counts, and timestamps. They add configurable word fields, ranking fields, and limit behavior. The latest documentation-only revision was made 2026-10-23. The original developer has not been represented as approving or endorsing these changes.

## License basis

AnkiWeb Terms: https://ankiweb.net/account/terms

The AnkiWeb terms state that an add-on must be AGPLv3 or compatible and that add-ons without an explicit license are **assumed to be AGPLv3**. Because the original source package has no license statement but bears the official AnkiWeb add-on ID, this edition is distributed as **AGPL-3.0-only**, relying on those platform terms. The particular text of the original author's license was not separately found in the supplied archive. This is a documented inference from publication under the platform terms, not an invented license notice by Stewmat.

Copyright in original code remains with Stewmat; copyright in separately original modifications remains with Zachary Hoeffner. Nothing here implies transfer of authorship, additional permissions, or endorsement.

## Related but not claimed as an upstream source

Known Word Manager by abdnh (https://github.com/abdnh/anki-known-word-manager) is another derivative of the same family. No code from that project is claimed to have been used here.

## License text included with the distribution

The full, unmodified GNU Affero General Public License version 3 is included in `LICENSE`. The release uses `AGPL-3.0-only`; see the license-basis explanation above.


## Modernization

On 2026-10-23 the add-on was substantially refactored into separate modules. The earlier source attribution and 2020 upstream origin remain applicable. The ranking, query handling, tagging and saved-count behavior were changed as described in README.md and CHANGELOG.md.
