---
status: OPEN
session_id: tkinter-focus-bug
date_created: 2026-05-17
last_updated: 2026-05-17
---

# Debug Session: tkinter-focus-bug

## Symptom

- Entry fields and buttons in the GUI often require multiple clicks before they accept input or activate.

## Expected

- A single click should focus an input field.
- A single button click should trigger the intended action.

## Hypotheses

- HYP-001: A form-reset path is stealing focus immediately after widget interaction.
- HYP-002: The process table selection callback is firing too aggressively and disrupting entry focus.
- HYP-003: A widget in the layout is taking focus on mouse interaction and preventing intended targets from keeping focus.
- HYP-004: The issue is caused by a macOS `Tkinter` focus quirk that needs explicit focus management in the GUI layer.
- HYP-005: Button clicks are being ignored because selection-clearing logic runs before the command action fully completes.

## Evidence Log

- EVID-001: Entry click logs show a single click produces immediate `FocusIn` for `pid_entry`, `arrival_entry`, `burst_entry`, and `priority_entry`.
- EVID-002: `Add Process` fires on the first click and completes immediately.
- EVID-003: `clear_form()` runs during `Add Process`, and while doing so it clears the `Treeview` selection.
- EVID-004: Clearing the `Treeview` selection triggers `on_process_selected()` again with an empty selection right after `Add Process`.
- EVID-005: After add/clear operations, focus remains on the button widget instead of returning to the first input field.

## Status

- Fix applied and awaiting user verification.
