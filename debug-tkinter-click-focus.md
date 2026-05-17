[OPEN] Tkinter click/focus debugging session

- Session ID: `tkinter-click-focus`
- Symptom: Mouse clicks on entry fields and buttons sometimes require multiple clicks, while `Tab` navigation works reliably.
- Scope: `src/gui_app.py`
- Status: Collecting runtime evidence before any further logic changes.

## Hypotheses

1. macOS-specific control selection in `gui_app.py` is mixing `tk` and `ttk` widgets in a way that breaks normal mouse focus/click behavior.
2. A widget is immediately stealing focus back to `pid_entry` after mouse interaction, so clicks appear to fail.
3. A tree-selection or form-reset event fires during clicks and interferes with button activation or entry focus.
4. Existing debug/instrumentation side effects are flooding the event loop or changing timing enough to affect clicks.
5. The button press is reaching the widget, but validation or form state causes the action to appear ignored on early clicks.

## Evidence Plan

1. Start the debug server and collect click/focus logs.
2. Instrument only entry/button/focus-related event paths in `gui_app.py`.
3. Reproduce the issue and compare event order for first click vs later clicks.
4. Identify the exact handler or widget transition consuming the click.

## Evidence Analysis

| ID  | Hypothesis                                                                                                                                | Status    | Evidence Summary                                                                                                                                                                        |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------- | --------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A   | macOS-specific control selection in `gui_app.py` is mixing `tk` and `ttk` widgets in a way that breaks normal mouse focus/click behavior. | CONFIRMED | Log line 1 shows `platform=darwin` and `use_classic_controls=true`; lines 2-23 show clicks do reach widgets normally, so the remaining platform-specific branch is the strongest cause. |
| B   | A widget is immediately stealing focus back to `pid_entry` after mouse interaction, so clicks appear to fail.                             | REJECTED  | Focus returns to `pid_entry` only after successful `add_process` via `clear_form` on lines 19-23, not during normal field clicks.                                                       |
| C   | A tree-selection or form-reset event fires during clicks and interferes with button activation or entry focus.                            | REJECTED  | No tree-selection events appear in the reproduction log, and `clear_form` fires only after `add_process` succeeds.                                                                      |
| D   | Existing debug/instrumentation side effects are flooding the event loop or changing timing enough to affect clicks.                       | REJECTED  | The reproduction log is ordered and complete; button press, release, and `add_process` execution all happen within 2 ms on lines 17-21.                                                 |
| E   | The button press is reaching the widget, but validation or form state causes the action to appear ignored on early clicks.                | REJECTED  | The first `Add Process` click succeeds with valid values on lines 17-21 and increments `process_count` to 1.                                                                            |

## Root Cause

Runtime evidence shows the mouse events themselves are not being swallowed: entries receive press/release/focus on the first click, and the first `Add Process` click invokes `add_process` immediately. The strongest remaining cause is the macOS-only fallback that forces classic `tk.Entry` and `tk.Button` controls instead of the normal `ttk` widgets. The next step is to remove that platform-specific fallback and verify behavior again while keeping instrumentation in place.

## Iteration 2 Evidence

- Reproduced again after switching to standard `ttk` controls.
- Log lines `47-61` and `154-179` show first-click focus plus real key presses landing in the intended fields.
- Log lines `159-165` and `279-285` show both `Add Process` clicks invoking `add_process` successfully on the first click and increasing `process_count` from `1` to `2`.
- The local runtime is `python 3.10.0` with `Tk 8.6.11` on macOS `aqua`.

## Updated Conclusion

The current `src` code is no longer showing a reproducible logic-level click/focus bug in runtime logs. On this machine, the remaining symptom is more consistent with a macOS Tk runtime issue than with application event handling. The strongest environmental signal is the older `Tk 8.6.11` build on macOS, which matches known reports of mouse/focus oddities on Aqua Tk builds.

## Post-Fix Comparison

- `post-fix` log line `2` confirms the startup mitigation moved focus to `pid_entry` before interaction.
- `post-fix` log lines `49-65` still show correct typing and first-click focus movement across `PID`, `Arrival`, `Burst`, and `Priority`.
- The user still reports the issue despite the normal event flow in the logs.

## Comparative Conclusion

The mitigation improved initial focus state but did not change the underlying user-visible symptom. Because both `pre-fix` and `post-fix` logs show normal field interaction while the user still experiences the bug, the remaining root cause is most likely outside the application logic and inside the local macOS Tk runtime (`Python 3.10.0`, `Tk 8.6.11`, `aqua`).
