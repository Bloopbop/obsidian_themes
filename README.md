# MyCustomTheme1

An Obsidian theme after Jackson Pollock's black pourings of 1951. Notes are raw canvas, the app around them is black enamel, and the enamel is getting in.

![Light mode](images/light.png)
![Dark mode](images/dark.png)

This folder is both the repository and an Obsidian vault for working on the theme. Open it as a vault and the theme is already on.

## Install in another vault

Copy `.obsidian/themes/MyCustomTheme1` into that vault's `.obsidian/themes` folder, then choose it in **Settings → Appearance → Themes**.

## Change it

1. Edit `source/theme.src.css` (styles) or `source/build.py` (the ink shapes).
2. Run `python3 source/build.py`. It needs only Python 3.8 or later.
3. Check `Test notes/` in light and dark.

`theme.css` is generated, so edits made there are lost on the next build.

| Setting (section 1) | Controls |
|---|---|
| `--mct-margin-ink` | Margin stains, 0 turns them off. Dark mode has its own value. |
| `--mct-frame-ink` | Sidebar pours |
| `--mct-drift` | Length of one sidebar drift, `0s` stops it |

## Known limits

- Headings use Phosphate, which ships with macOS and has only capitals. Other systems fall back to Impact or Arial Black.
- Margin stains need space beside the text, so narrow panes don't show them.
- Tested on Obsidian 1.16.2 for macOS. Not tested on phones or tablets, or with community plugins.
