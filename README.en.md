![Milk Tea Chibi. A fictional photo and a colored-pencil sticker.](docs/banner.jpg)

# Milk Tea Chibi

[中文](README.md) · [Skill ZIP v1.1.0](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.1.0/milk-tea-chibi-v1.1.0.zip) · [Kuri sample pack](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.1.0/kuri-example-v1.1.0.zip)

Attach a photo and select **`$milk-tea-chibi`** for six separate illustrations. The set includes a standing front view, a signature pose, a character sheet and three everyday gestures. Text descriptions and group portraits work too.

<p align="center">
  <img src="examples/rider.png" width="31%" alt="A cyclist waving with a helmet under his arm">
  <img src="skills/milk-tea-chibi/assets/hero.png" width="31%" alt="Kuri turning around in her red headphones">
  <img src="examples/photographer.png" width="31%" alt="A photographer looking to one side, a finger on the shutter">
</p>

Version 1.1 starts with a neutral front view. A standing character in a regular top and pants is about three heads tall. Hair to chin, chin to hem, and hem to soles take up roughly **33%, 28%, and 39%** of the visible figure. Each gesture starts from the same front view. Seated poses leave more space around the figure. The subject’s expression, stance and situation guide the next pose. A quiet portrait can keep both feet on the ground. A cyclist meeting a friend might wave with a helmet in hand.

## Install

Use a Codex environment that supports image generation and reference images. Send this line to Codex.

```text
Please use $skill-installer to install https://github.com/Candle-Git/milk-tea-chibi/tree/v1.1.0/skills/milk-tea-chibi
```

For manual installation, extract the [skill ZIP](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.1.0/milk-tea-chibi-v1.1.0.zip) into `$CODEX_HOME/skills/`. The default entry point is `~/.codex/skills/milk-tea-chibi/SKILL.md`. Back up an older version outside the skills directory before upgrading. Restore custom brushwork and layout samples individually. Keep the new `assets/standing.png` for the three-head proportions.

Restart Codex, start a new chat and attach your photo or [Kuri’s fictional portrait](examples/input.jpg). The entire request can be the skill name.

```text
$milk-tea-chibi
```

A full set takes multiple generations and may require retries. Availability, time and usage limits depend on your account. The built-in image tool needs no separate API key for this skill.

## Choose what to draw

- With no quantity specified, receive five square transparent PNGs and an opaque portrait sheet. The sheet includes front, side and rear views, three expressions, three details and five color swatches. An additional character note helps you continue later.
- For a smaller request, say “One signature sticker only”, “Just the character sheet” or “Only the front view and two poses”.
- Group photos default to one set for the whole group. Ask for “one sticker together” or “a set for each person” to change that.

![Kuri in a new chat, five transparent stickers and one portrait sheet](docs/v11-set.jpg)

[Download the six originals and character note](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.1.0/kuri-example-v1.1.0.zip) · [Barista front view](examples/barista.png) · [Photographer sheet](examples/photographer-sheet.png)

## Return to a favorite character

Attach the character’s own `hero.png` and `standing.png`, plus the optional `character.md`.

```text
Use $milk-tea-chibi for one more pose. Keep the expression from the hero and the proportions from the front view. Draw both hands around a warm drink, eyes lowered toward the cup. One transparent full-body PNG.
```

The local checker can verify the six expected files with `uv run skills/milk-tea-chibi/scripts/check_art.py --full-set output`. It can catch a missing sheet or identical pixels. Add `--compare points.json` to check proportions using manually observed landmarks. See [the coordinates for the downloadable sample](docs/kuri-points.json). Check hands, expression, poses and back views visually.

[Field notes in Chinese](docs/field-notes.md) · [More prompts and checks](docs/recipes.md) · [Usage and credits](USAGE.md)

The photos and original characters in the examples are AI-generated. Use material you have permission to share with your image service. Keep private photos out of public repositories and issues.
