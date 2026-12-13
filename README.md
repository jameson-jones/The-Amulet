# The Amulet

![The Amulet](game/gfx/backgrounds/castle_exterior_burned_mural.png)

**A choose-your-own-adventure body horror visual novel, built in Ren'Py.** *Version 1.0*

You've been on the run for years. Tonight the wolves are close, the forest is closing in, and a castle that appears on no map is the only thing left standing between you and the dark. Inside is a man who paints with his own melted hand, an eye-shaped amulet that seems to know you, and a village whose "safe haven" may not be safe at all.

*The Amulet* is a short, replayable horror story told in pixel art, with a dread-heavy soundscape of howling wolves, dripping water, rattling chains and something wet moving where it shouldn't. Every choice can kill you. Some of what you need to survive can only be learned by dying first.

![The Marshal's bedroom](game/gfx/backgrounds/marshals_bedroom.png)

> **Content notice:** body horror, gore, bodily mutilation, characters wearing human skin, violence, suffocation and character death. Not intended for young players.

## Features

- **8 endings** across a branching story. Several are deaths, and one is a victory you may not want.
- **A 20-second decision timer** in the opening scene. Hesitate and the wolves decide for you.
- **A spell you have to type from memory.** There is no multiple choice at the climax, just a text prompt and whatever you managed to piece together.
- **A key puzzle with a shuffled answer.** The options are randomised each run, so you can't memorise a button position.
- **Knowledge is the real inventory.** Nothing carries over between runs except what you remember.
- **Hand-built atmosphere:** 19 pixel-art backgrounds, 4 characters with 8 facing directions each, 8 illustrated ending screens, plus fog, rain, drifting dust, flickering firelight, a vignette, screen shake and slow camera pushes.
- **36 sound effects and music tracks** layered on separate ambience channels.

![The village street](game/gfx/backgrounds/village_street.png)

<details>
<summary>The 8 endings (spoilers: names only)</summary>

| Ending |
|---|
| Out of Time |
| Eaten |
| Trapped |
| Monster |
| Masterpiece |
| Silent |
| Anticlimactic |
| The Marshal |

</details>

## Playing

*The Amulet* is a Ren'Py project, so you run it through the free Ren'Py SDK.

1. Download and install the [Ren'Py SDK](https://www.renpy.org/latest.html). The game was built with **Ren'Py 8.6.2**.
2. Clone or download this repository.
3. Open the Ren'Py launcher and choose **Preferences → Projects Directory** to point it at the folder that *contains* this repository's folder, or copy the project folder into your existing projects directory.
4. Select **The Amulet** in the project list and click **Launch Project**.

Headphones are strongly recommended. Playing with the lights off is at your own risk.

To make a standalone build, select the project in the launcher and use **Build Distributions**.

## Repository layout

```
game/
  script.rpy      the story, branching and endings
  fx.rpy          transitions, camera motion, the timed-choice and key-choice screens
  images.rpy      image and audio definitions
  tests.rpy       automated playthrough tests for every ending
  screens.rpy, gui.rpy, options.rpy   Ren'Py interface and project settings
  gfx/            backgrounds, characters, effects, key art, ending screens
  audio/          music and sound effects
  fonts/          DejaVu Serif
  gui/            interface graphics
```

## Credits

- **Story:** Kieran Edwards
- **Code, art and sound:** Jameson Jones

Created as a final project for Horror Fiction Studies at the Illinois Mathematics and Science Academy (November 2026).

Made with [Ren'Py](https://www.renpy.org/). Credits for the engine, fonts and third-party assets are in [CREDITS.md](CREDITS.md).

## License

This project uses different licenses for different parts, because not everything in it is ours to license.

| Part | License |
|---|---|
| **Code**: the Ren'Py scripts written for this project (`script.rpy`, `fx.rpy`, `images.rpy`, `tests.rpy`) | [MIT](LICENSE) |
| **Story and original creative work**: the narrative text, and any art or audio made by the authors | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): share and adapt with credit, **not for commercial use** |
| **Third-party assets**: sounds and images made by other creators, the DejaVu fonts, and the Ren'Py template files (`gui.rpy`, `screens.rpy`, `options.rpy`, `gui/`) | **Not covered by our licenses.** Each keeps its creator's terms; see [CREDITS.md](CREDITS.md) |

Where this table and the single `LICENSE` file seem to disagree, this table wins. The MIT license applies to the code only.