# MyCustomTheme1

An Obsidian theme after Jackson Pollock's black pourings of 1951. Notes are raw canvas, the app around them is black enamel, and the enamel is getting in.

![Light mode](images/light.png)
![Dark mode](images/dark.png)

This folder is both the repository and an Obsidian vault for working on the theme. It holds three themes: MyCustomTheme1, [RalphSteadman](#ralphsteadman) and [RumpusAndPip](#rumpusandpip). Open it as a vault and RalphSteadman is on; switch in **Settings → Appearance → Themes**.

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

# RalphSteadman

An unofficial homage to the pen-and-splatter drawings of Ralph Steadman. Notes are cartridge paper and Indian ink, headings are scrawled, and three monsters take turns crossing the screen.

![Light mode, with a monster running along the bottom](images/ralph-steadman-light.png)
![Dark mode, with a hound crossing the page](images/ralph-steadman-dark.png)
![New tab, with a monster at a typewriter](images/ralph-steadman-new-tab.png)

## Install RalphSteadman

1. Copy `.obsidian/themes/RalphSteadman` into your vault's `.obsidian/themes` folder. Keep the folder name, or Obsidian won't list the theme.
2. Choose **RalphSteadman** in **Settings → Appearance → Themes**.
3. Clear any **Text font** and **Interface font** on the same page to see the theme's own lettering.

## Adjust the monsters

They stop if your system is set to reduce motion. The [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin gives you these controls:

| Setting | Controls |
|---|---|
| Cage the monsters | Nothing runs across the screen |
| Mop the floor | No spatter in the margins or behind headings |
| Time between visits | Seconds for all three monsters to have had a turn, 60 by default |
| Monster size | Half to double size |

## Change RalphSteadman

Edit `theme.src.css` (styles), `lettering.py` (the heading letters), `monsters.py` (the creatures) or `marks.py` (the splats) in `source/RalphSteadman/`, then run:

```
pip install shapely fonttools brotli pillow
python3 source/RalphSteadman/build.py
```

## RalphSteadman limits

- The monsters briefly cover text as they pass, and the hound crosses the middle of the page.
- The heading letters are all capitals.
- Margin spatter needs space beside the text, so narrow panes don't show it.

All lettering and creatures are original; none is Ralph Steadman's artwork, and he has no connection with the theme. The embedded Courier Prime font is under the [SIL Open Font License](source/RalphSteadman/fonts/LICENSE).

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
