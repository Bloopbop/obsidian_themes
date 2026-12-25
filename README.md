# MyCustomTheme1

An Obsidian theme after Jackson Pollock's black pourings of 1951. Notes are raw canvas, the app around them is black enamel, and the enamel is getting in.

![Light mode](images/light.png)
![Dark mode](images/dark.png)

This folder is both the repository and an Obsidian vault for working on the theme. It holds eight themes: MyCustomTheme1, [RalphSteadman](#ralphsteadman), [RumpusAndPip](#rumpusandpip), [Emberdeep](#emberdeep), [Abyssal Span](#abyssal-span-ember--shadow), [Apollo 11](#apollo-11-tranquility-base), [Deep Sea](#deep-sea-bioluminescence) and [Vinyl Studio](#vinyl-studio-side-a). Open it as a vault and Emberdeep is on; switch in **Settings → Appearance → Themes**.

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

---

# Emberdeep

An Obsidian theme set on the last bridge over an abandoned foundry-mine. The view header is the roadway, your note is a pier of the bridge, and the chasm shows on either side. Charcoal, silver and ember; the text only ever sits on solid stone.

![Dark mode, with the Kilnwyrm passing behind a note](images/emberdeep-dark.png)
![Light mode](images/emberdeep-light.png)
![New tab, with the whole bridge](images/emberdeep-new-tab.png)

## Install Emberdeep

1. Copy `.obsidian/themes/Emberdeep` into your vault's `.obsidian/themes` folder. Keep the folder name, or Obsidian won't list the theme.
2. Choose **Emberdeep** in **Settings → Appearance → Themes**.
3. Clear any **Text font** and **Interface font** on the same page to see the theme's own lettering.

## What moves

| Where | What happens |
|---|---|
| Both sidebars closed | The Kilnwyrm, a stone serpent with a coal fire inside, dives through the chasm behind the note |
| Open tab | Its lantern pulses |
| Sidebars | Embers rise |
| Scrolling down a note | The chasm glows hotter the deeper you read |
| Pointing at the status bar | Soot-newts look over the edge and blink |
| Pointing at a callout | Light runs along its lintel, which spells the callout's type in masons' marks |

It all stops if your system is set to reduce motion. The [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin gives you these controls:

| Setting | Controls |
|---|---|
| Let the Kilnwyrm sleep | Nothing passes behind the note |
| Damp the embers | No sparks in the sidebars |
| Steady lantern | The open tab glows without pulsing |
| Fill in the chasm | Plain stone from edge to edge behind notes |
| Time between dives | Seconds from one Kilnwyrm to the next, 90 by default |

## Change Emberdeep

Edit `source/Emberdeep/theme.src.css` (styles) or `art.py` (everything drawn), then run `python3 source/Emberdeep/build.py`. It needs only Python 3.8 or later.

## Emberdeep limits

- The chasm and the Kilnwyrm need space beside the text. Narrow panes, and notes with **Readable line length** off, show plain stone.
- Tested on Obsidian 1.16.2 for macOS. Not tested on phones or tablets, or with community plugins, including Style Settings.

The setting, creatures, masons' marks and artwork are original. The embedded fonts (Grenze, Faustina and Alegreya Sans) are under the [SIL Open Font License](source/Emberdeep/fonts/LICENSE).

---

# Abyssal Span: Ember & Shadow

An Obsidian theme cut like a wood engraving, looking straight down from the last bridge. Your note is a causeway of broken slabs; past its edges, arcades fall away to a fire behind the page. Silver light marks where you are, ember marks where you can go.

![Dark mode, with the demon falling past a note](images/abyssal-span-dark.png)
![Light mode, printed in charcoal on ash](images/abyssal-span-light.png)
![New tab, with someone holding the bridge](images/abyssal-span-new-tab.png)

## Install Abyssal Span

1. Copy `.obsidian/themes/AbyssalSpanEmber&Shadow` into your vault's `.obsidian/themes` folder. Keep the folder name, or Obsidian won't list the theme.
2. Choose **AbyssalSpanEmber&Shadow** in **Settings → Appearance → Themes**.
3. Clear any **Text font** and **Interface font** on the same page to see the theme's own lettering.

## What moves in Abyssal Span

| Where | What happens |
|---|---|
| Both sidebars closed | A horned demon falls past the note, shrinks away behind it, and the fire flares |
| Open tab | The crystal on its staff pulses |
| Sidebars | Embers drift |
| New tab | The staff and the fire flicker |
| Pointing at the status bar | The dark climbs over the edge, with things blinking in it |
| Pointing at a callout | Light runs down its runes, which spell an old word for the callout's type |

It all stops if your system is set to reduce motion. The [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin gives you these controls:

| Setting | Controls |
|---|---|
| Leave it at the bottom | The demon never falls |
| No embers | Nothing drifts in the sidebars |
| Steady staff | The open tab glows without pulsing |
| Cover the drop | Plain stone from edge to edge behind notes |
| Time between falls | Seconds from one fall to the next, 90 by default |

## Change Abyssal Span

Edit `theme.src.css` (styles) or `art.py` (everything drawn) in `source/AbyssalSpan/`, then run `python3 source/AbyssalSpan/build.py`. It needs only Python 3.8 or later. `burin.py` is the engraving tool that `art.py` draws with.

## Abyssal Span limits

- The drop and the demon need space beside the text. Narrow panes, and notes with **Readable line length** off, show plain stone.
- While you point at the status bar, the dark covers the bottom right corner of the note.
- Tested on Obsidian 1.16.2 for macOS. Not tested on phones or tablets, or with community plugins, including Style Settings.

The setting, creatures and artwork are original. The runes follow the elder futhark. The embedded fonts (Metamorphous, Spectral and Proza Libre) are under the [SIL Open Font License](source/AbyssalSpan/fonts/LICENSE).

---

# Apollo 11: Tranquility Base

Reading a note is the landing. You start 50,000 feet up; as you scroll, the Moon comes closer behind the page and the status bar counts down to the surface. Dark mode is the view from the window, light mode is the printed flight plan.

![Dark mode, partway down a note with the 1202 alarm showing](images/apollo-11-dark.png)
![Light mode](images/apollo-11-light.png)
![The new tab screen: the lunar module, a flag and an astronaut, with Earth overhead](images/apollo-11-new-tab.png)

## Install Apollo 11

1. Copy `.obsidian/themes/Apollo11TranquilityBase` into your vault's `.obsidian/themes` folder.
2. Choose **Apollo11TranquilityBase** in **Settings → Appearance → Themes**.

The folder must keep that name. Obsidian skips a theme whose folder and `manifest.json` names differ.

## What moves in Apollo 11

| Where | What happens |
|---|---|
| Behind a note | Scrolling brings the ground closer. At the last line you see the lander's shadow and the dust it raises. |
| Status bar | The lander flies its approach as you scroll, beside its program number and altitude. A 1202 alarm lights on the way down, and the contact light at the end. |
| Note header | A line shortens and a clock runs down from 12:35 as you read. |
| Sidebars | Two layers of stars drift at different speeds behind Orion, Cassiopeia and Scorpius. |
| Command palette | Eight flight controllers answer GO, one after another. |
| Dialogs | Faint scanlines, with a slow band of light passing down |
| Callouts | Each opens with a call such as CAPCOM, GO or ABORT. Point at one and its tone shifts along the line. |

The graph view is drawn over a map of the flight to the Moon and back.

With "reduce motion" on in your system settings, the ground, stars and dialogs hold still. The numbers and the status bar lander still follow your scrolling.

With the Style Settings plugin you can hold the ground in orbit, cover the Moon, hide the telemetry, fix the stars, remove the scanlines, or change how bright the ground is in dark mode.

## Change Apollo 11

Edit `theme.src.css` (styles) or `art.py` (drawings) in `source/Apollo11TranquilityBase`, then run `python3 source/Apollo11TranquilityBase/build.py`. The Moon pictures in `plates/` come from `moon.py`, which you only need to run to change the Moon itself. That one needs macOS and takes about half a minute.

## Apollo 11 limits

- The Moon needs space beside the text. Narrow panes, and notes with **Readable line length** off, show a plain page.
- A note short enough to fit on screen stays at 50,000 feet, because there is nothing to scroll.
- The status bar display is hidden in windows narrower than 760 pixels.
- With several panes open, clicking into a sidebar resets the status bar display until you click back into a note.
- Tested on Obsidian 1.16.2 for macOS. Not tested on phones or tablets, or with community plugins, including Style Settings.

The terrain is invented, not a map of the landing site. This is an unofficial theme, not connected with NASA. The embedded fonts (Jost, Libre Franklin, B612, B612 Mono and DSEG7) are under the [SIL Open Font License](source/Apollo11TranquilityBase/fonts/LICENSE).

---

# Deep Sea: Bioluminescence

In the deep sea, light is what happens when something is touched. Typing stirs the line you are on, and lines and files you have just left keep glowing for a moment behind you. Light mode shows the same animals as a laboratory does, cleared and stained on a light table.

![Dark mode, with the cursor's line lit and a siphonophore in the margin](images/deep-sea-dark.png)
![Light mode, with the animals stained blue and magenta](images/deep-sea-light.png)
![The new tab screen: an anglerfish lit by her own lure](images/deep-sea-new-tab.png)

## Install Deep Sea

1. Copy `.obsidian/themes/DeepSeaBioluminescence` into your vault's `.obsidian/themes` folder.
2. Choose **DeepSeaBioluminescence** in **Settings → Appearance → Themes**.

The folder must keep that name. Obsidian skips a theme whose folder and `manifest.json` names differ.

## What lives in Deep Sea

| Where | What happens |
|---|---|
| The line you are on | Each keystroke brightens it and a pause lets it settle. When you leave, it fades over 2.6 seconds. |
| Beside a note | A siphonophore, a colony that can outgrow a blue whale, runs the whole length of the note. Scroll to swim along it. |
| File explorer | A chart of the trench. Folders inside folders are deeper zones, from 200 m down to 10,935 m, and the water darkens. Files glow as you pass over them. |
| Sidebars | A jellyfish swims up through the chart. Close both sidebars and it swims beside the note instead. |
| Tags | Each is one of five animals, chosen by its first letter, so a tag is always the same creature. |
| Callouts | Every kind has its own row of lights, as lanternfish species do. Point at one and a pulse runs along it. |
| Active tab | A row of lights with a pulse travelling along it |
| Status bar and graph view | An echo sounder that pings every 7 seconds, and a sonar screen with your notes as the contacts |
| New tab (dark mode) | A small light. Move the pointer closer and wait. |

With "reduce motion" on in your system settings, nothing moves by itself and the glow comes and goes without fading.

With the Style Settings plugin you can still the water, remove the jellyfish or the siphonophore, silence the sonar, hide the depths, let the anglerfish sleep, or change how long the wake lasts (0.4 to 8 seconds).

## Change Deep Sea

Edit `theme.src.css` (styles) or `art.py` (drawings) in `source/DeepSeaBioluminescence`, then run `python3 source/DeepSeaBioluminescence/build.py`. The jellyfish, siphonophore and anglerfish come from `animals.html`. To change one, edit it, open it in Chrome, click each picture to save it into `specimens/`, and build again.

## Deep Sea limits

- The siphonophore needs space beside the text. Narrow panes, and notes with **Readable line length** off, show plain water.
- The jellyfish beside a note needs a single pane, in a window at least 1,180 pixels wide.
- The depths come from how far a folder is nested. They don't measure anything.
- Tested on Obsidian 1.16.2 for macOS. Not tested on phones or tablets, or with community plugins, including Style Settings.

The artwork is original. The embedded fonts (Sansita Swashed, Rosario, Cabin and Sometype Mono) are under the [SIL Open Font License](source/DeepSeaBioluminescence/fonts/LICENSE).

---

# Vinyl Studio: Side A

Your note is a side of a record, and you are what plays it. Scrolling turns the record and carries the arm in toward the label. Typing kicks the needle of the VU meter. Stop, and both stop. Dark mode is a black pressing under a lamp, and light mode is a teal one by day.

![Dark mode, with a record and tonearm beside the note and the meter reading a keystroke](images/vinyl-studio-dark.png)
![Light mode, with the teal pressing](images/vinyl-studio-light.png)
![The new tab screen: a turntable with the arm on the record](images/vinyl-studio-new-tab.png)

## Install Vinyl Studio

1. Copy `.obsidian/themes/VinylStudioSideA` into your vault's `.obsidian/themes` folder.
2. Choose **VinylStudioSideA** in **Settings → Appearance → Themes**.

The folder must keep that name. Obsidian skips a theme whose folder and `manifest.json` names differ.

## What plays in Vinyl Studio

| Where | What happens |
|---|---|
| Beside a note | A record, half out of the sidebar. The arm shows how far through the note you are, from the lead-in groove to the run-out. |
| Status bar | A VU meter. Each key kicks the needle to 0 or into the red, and it falls back when you pause. |
| Tabs | Record sleeves. The open one is pulled up with its record half out. A title's first letter picks the sleeve art. |
| File explorer | A record shop's bin: folders are divider cards and files are spines. Acoustic foam covers the wall behind it, or perforated tile in light mode. |
| Callouts | The back of a sleeve. The kind is printed on an obi, the paper band round a Japanese pressing, when the callout is tall enough for the word. |
| Marks | Highlights are masking tape, inline code is label-maker tape and tags are price stickers. A finished task gets the adapter that fills the hole in a 45. |
| Graph view | Your notes lie on a record. |
| New tab | A turntable running at a true 33⅓ rpm. Move the pointer over it and the arm swings across. Leave it there for 22 minutes and it plays the whole side. |

With "reduce motion" on in your system settings, the record and the needle stay still. The arm still follows your scrolling.

With the Style Settings plugin you can clear the record away, stop the platter, mute or remove the meter, strip the walls, set note titles in a plainer face, or change how fast the needle falls (0.6 to 4 seconds).

## Change Vinyl Studio

Edit `theme.src.css` (styles) or `art.py` (drawings) in `source/VinylStudioSideA`, then run `python3 source/VinylStudioSideA/build.py`. The record, arm, label and meter come from `studio.html`. To change one, edit it, open it in Chrome, click each picture to save it into `hardware/`, and build again.

## Vinyl Studio limits

- The record needs space beside the text, so it shrinks with the margin and disappears in panes under 960 pixels wide or with **Readable line length** off.
- Short notes that don't scroll leave the arm at the start.
- The meter answers to the caret, so clicking or using the arrow keys moves the needle too. It is hidden in windows under 640 pixels wide.
- Note titles are set in Monoton, which has no lowercase. Letters it lacks appear in another face.
- Tested on Obsidian 1.16.2 for macOS. Not tested on phones or tablets, or with community plugins, including Style Settings.

The artwork is original. The embedded fonts (Monoton, Corben, Andada Pro, Familjen Grotesk and DM Mono) are under the [SIL Open Font License](source/VinylStudioSideA/fonts/LICENSE).
