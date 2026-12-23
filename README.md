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

---

# RumpusAndPip

An Obsidian theme by a cartoonist who has had something. Rumpus, a boneless cat made of melting 60s ribbon, chases Pip, a mouse who has never once worried. The frame goes wild; the page stays calm enough to read.

![Light mode, with Rumpus leaping over Pip](images/rumpus-and-pip-light.png)
![Dark mode, with Rumpus tumbling back as a ball](images/rumpus-and-pip-dark.png)
![New tab, with the two of them running in circles](images/rumpus-and-pip-new-tab.png)

## Install RumpusAndPip

1. Copy `.obsidian/themes/RumpusAndPip` into your vault's `.obsidian/themes` folder. Keep the folder name, or Obsidian won't list the theme.
2. Choose **RumpusAndPip** in **Settings → Appearance → Themes**.
3. Clear any **Text font** and **Interface font** on the same page to see the theme's own lettering.

## Adjust the chase

Two chases run every minute along the bottom of the window. They stop if your system is set to reduce motion. The [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin gives you these controls:

| Setting | Controls |
|---|---|
| Call off the chase | Nothing runs across the screen |
| Sober up | Removes the sidebar pattern and the drips |
| Time between chases | Seconds for one full round of both chases, 60 by default |
| Size of the runners | Half to double size |

## Change RumpusAndPip

Edit `source/RumpusAndPip/theme.src.css` (styles), `cast.py` (the characters) or `scenery.py` (everything else drawn), then run `python3 source/RumpusAndPip/build.py`. It needs only Python 3.8 or later.

## RumpusAndPip limits

- While it runs, the chase briefly covers the bottom lines of a note.
- Tested on Obsidian 1.16.2 for macOS. Not tested on phones or tablets, or with community plugins, including Style Settings.

The characters and artwork are original. The embedded fonts (Shrikhand, Bitter and Grandstander) are under the [SIL Open Font License](source/RumpusAndPip/fonts/LICENSE).
