# Kanji Top Nth Words Finder, rewritten edition (2026)
# Original add-on: Known Kanji Manager by Stewmat (2020).
# Adapted by Zachary Hoeffner, 2023-2026.
# SPDX-License-Identifier: AGPL-3.0-only
"""Anki integration. The read-only preview precedes any collection changes."""
from aqt import mw
from aqt.qt import QAction
from aqt.operations import QueryOp, CollectionOp
from aqt.utils import askUser, showWarning, tooltip, showInfo
from .config import Settings
from .engine import build_plan, apply_plan


def start() -> None:
    try:
        settings = Settings.from_dict(mw.addonManager.getConfig(__name__) or {})
    except (ValueError, TypeError) as exc:
        showWarning(f'Kanji Top Nth Words Finder configuration error:\n{exc}')
        return

    def preview(plan):
        s = plan.summary
        message = (f'Kanji characters: {s.kanji}\nKanji notes: {s.kanji_notes}\n'
                   f'Matching vocabulary notes: {s.vocabulary_notes}\n'
                   f'Rank tags to add: {s.tags_added}\nRank tags to remove: {s.tags_removed}\n'
                   f'Kanji count fields to update: {s.count_updates}\n'
                   f'Total notes affected: {s.affected_notes}\n\n'
                   f'Count fields are refreshed only when the numeric count changes.\n'
                   f'Existing ranking tags are reconciled across the collection.\n')
        if s.warnings:
            message += '\nWarnings (first ten):\n' + '\n'.join(s.warnings)
        if not s.affected_notes:
            showInfo(message + '\n\nNo changes needed.')
            return
        if not askUser(message + '\n\nApply these changes? You can undo them in Anki.'):
            return

        def operation(col):
            changes = apply_plan(col, plan, settings)
            # A no-op has no collection changes. QueryOp was used for analysis.
            return changes if changes is not None else col.update_notes([])

        CollectionOp(parent=mw, op=operation).success(
            lambda _changes: tooltip(f'Kanji ranking updated: {s.affected_notes} notes.')
        ).failure(lambda exc: showWarning(f'Could not apply changes: {exc}')).run_in_background()

    QueryOp(parent=mw, op=lambda col: build_plan(col, settings), success=preview).failure(
        lambda exc: showWarning(f'Kanji ranking analysis failed: {exc}')
    ).run_in_background()


action = QAction('Tag Kanji Top Nth Words (Preview)', mw)
action.triggered.connect(start)
mw.form.menuTools.addAction(action)
