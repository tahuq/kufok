# pobem

pobem is a minifier for scalable graphics that reduces size and confirms the rendering is unchanged.

## Bloat

Design applications leave behind their own data, orphaned definitions, hidden objects and absurd numeric precision. Tiny artwork often weighs thirty times what it should. Aggressive cleanup can damage a drawing subtly enough that nobody sees it for a while.

## Usage

```sh
pobem badge.svg -o badge.small.svg
pobem --verify --precision 3 assets/glyphs/
pobem map.svg --keep-ids 'region-*'
```

Output is streamed unless a destination is given.

## Passes

- Remove comments, metadata and editor namespaces.
- Delete definitions that nothing references.
- Trim decimals.
- Rewrite path data compactly, choosing whichever form is briefer.
- Flatten wrappers with no effect.
- Deduplicate presentation rules.

## Verification

Both versions are rendered at multiple scales and differences measured. When they diverge, the tool narrows down the guilty transformation, skips it and tells you. Rounding tends to be the offender for drawings displayed big.

## Things that must survive

External code may rely on ids that appear unused inside the drawing. Keep them with `--keep-ids`. Title and description elements are retained by default because screen readers use them, and removing them saves almost nothing. The `viewBox` is never removed, since scaling depends on it.

## Security

SVG can carry scripts, event handlers and references to remote resources. A sanitising switch removes active content, sensible for untrusted submissions. Behaviour is only altered when you request it.

## Size summary

Sizes are listed plain and compressed. Network transfer depends on the gzipped number, which tends to shrink far less.

## Exit status

It exits 0 on success, 1 if verification forced a pass to be skipped and 2 for invalid XML.

## Running twice

A second pass is a no-op, hence safe to run automatically before every commit.

## Animations

Animated graphics are treated cautiously since apparently idle nodes can be referenced over time.

## Inline styles and fonts

Live text relies on installed typefaces and may shift elsewhere. The tool warns about this and suggests converting text to paths in the editor, which it does not attempt itself.

## Directory runs

Given a folder, it processes every file, prints a table and totals the savings. Files that would grow are left as they were.

## Configuration

A settings file disables chosen steps, and an inline marker protects one node.

## Installing

Verification requires an SVG rasteriser to be available; without one the flag stops with a clear message instead of silently skipping the check.

## Raster payloads

Raster pictures stored inside a drawing as base64 usually dominate its size, and none of the vector passes can help with them. They are listed with their dimensions so you can decide to link or recompress them.
