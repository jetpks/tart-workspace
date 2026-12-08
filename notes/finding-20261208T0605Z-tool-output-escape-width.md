# Finding — tool-call output with ANSI/ASCII escape sequences: green background ends N cells early (N = escape sequences on the line)

**Owner-reported 2026-12-08, in the TUI** (recorded for later — explicitly
NOT interrupting the running `subagent-notify-delivery` loop; the owner
asked that this be written down, not fixed now):

> on tool call outputs, in the tui, whenever the tool call output contains
> ascii escape sequences, it causes the green background to end N
> characters before the right edge of the display where N is the number of
> ascii escape sequences on the line. it looks like our counting math is
> off somewhere. also, we should probably strip the sequences since we
> don't render them.

## Likely locus (read-only pass, 2026-12-08, `main` @ `ba6db1f`)

- `lib/tart/render/tool_block.rb:48-49` — the tool block wraps each preview
  line and pads the rest of the row with the tool-output background:
  ```ruby
  Text.wrap(tool_line(name, result), width).each do |row|
    fill = [width - TUI.text_width(row), 0].max
  ```
  The residual `fill` is derived from `TUI.text_width(row)`; the wrap
  itself derives its break points from a width measure on the same string.
  If that measure counts an escape sequence's bytes (ESC `[` … final byte)
  as printable cells, BOTH the wrap break and the fill come out short by
  the sequence's length — the row's content is placed N cells left of
  where it should be and the background stops N cells before the right
  edge. That matches the observed symptom exactly: N tracks the number of
  sequences on the line, and the terminal itself renders zero cells for
  them (tart does not interpret them — it passes them through, so the
  terminal consumes them invisibly while the pad math still pays for them).
- `rg -n -i "ansi|escape|\\x1b|\\e\[|strip_.*seq|sanitize" lib/tart/render/`
  finds **no** escape-sequence handling anywhere in the render tree (the
  only hits are the `\x1b[1m[skill]\x1b[22m` label span in
  `transcript.rb:853`, which is emitted deliberately, and the bash
  "escape-cancel" comments). So the tool-output path neither strips nor
  measures the sequences today.

## Shape of the fix (for whoever picks it up)

1. **Strip at the tool-output boundary** (the owner's second point): the
   tool block preview should never carry raw escape sequences — strip
   CSI/OSC/SGR sequences (`\x1b\[[0-9;?]*[ -/][@-~]`, `\x1b\][^\x07]*\x07`,
   and bare `\x1b` + final byte forms) before wrapping, OR strip once at the
   point tool results enter the render model so every consumer (block
   preview, transcript, pty-tester captures) sees clean text. Check pi's
   oracle behavior first: pi's TUI shows raw output in the tool detail
   view — decide whether the *preview* strips while the *detail* preserves,
   and itemize it in the parity table if so (BRIEF §8: the instrument
   decides).
2. **Make the width measure escape-aware regardless** (`TUI.text_width` /
   the `Text.wrap` measure): a display-width function should count zero
   cells for a control sequence even if some other path still carries one
   (the `[skill]` label span proves deliberate SGR exists in the tree).
   Belt and braces: stripping fixes the tool block; an escape-aware width
   fixes every future path.
3. **Test:** a tool result containing N SGR sequences on one line renders a
   block row whose pad fills exactly to the viewport width (the row's
   background reaches the right edge), for N = 0, 1, 3; and the stored
   transcript text carries no ESC byte. The pty-tester's difference
   registry should never need a class for this.

## Suggested backlog line

`tool-output-escape-width` — strip ANSI/ASCII escape sequences from
tool-call output before render and make `TUI.text_width`/`Text.wrap`
escape-aware; green background currently ends N cells early (N = sequences
on the line). Repo tart; files `lib/tart/render/tool_block.rb` (+ the
`TUI.text_width` / `Text.wrap` home). Not started; recorded while the
`subagent-notify-delivery` loop runs, by the driver, outside `architecture/`
per the driver rule — fold into the ARCHITECT.md backlog at loop end.
