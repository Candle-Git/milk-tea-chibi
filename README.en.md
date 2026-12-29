![Milk Tea Chibi. Kuri as a fictional photograph and a colored-pencil sticker.](docs/banner.jpg)

# Milk Tea Chibi

[中文](README.md) · [Installable ZIP](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.0.0/milk-tea-chibi-v1.0.0.zip) · [Kuri sample pack](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.0.0/kuri-example-v1.0.0.zip)

Turn a photo, a group portrait or a character description into a hand-drawn chibi sticker with Codex. Ask for a single portrait or a set of six images. Keep the original expression and front view for the next pose.

<p align="center">
  <img src="examples/01-hello.png" width="31%" alt="A small wave">
  <img src="examples/02-break.png" width="31%" alt="Hands around a warm cup">
  <img src="examples/03-listen.png" width="31%" alt="Listening to music">
</p>

## Install

Use a Codex environment with image generation and reference-image support. Send this to Codex.

```text
Please use $skill-installer to install https://github.com/Candle-Git/milk-tea-chibi/tree/v1.0.0/skills/milk-tea-chibi
```

For manual installation, extract the [skill ZIP](https://github.com/Candle-Git/milk-tea-chibi/releases/download/v1.0.0/milk-tea-chibi-v1.0.0.zip) into `$CODEX_HOME/skills/`. The default file location is `~/.codex/skills/milk-tea-chibi/SKILL.md`. Move an existing custom copy somewhere safe first. Start a fresh chat. Restart Codex if needed.

The built-in image tool does not need a separate key for this skill. Availability, limits and costs depend on your account. Python is only used for optional local checks.

## Draw

Attach a photo you can use or try [Kuri, a fictional example](examples/input.jpg).

```text
Use $milk-tea-chibi to draw a full set from this photo. Keep the natural smile, the way the hair falls and the details of the outfit. Use small, everyday gestures.
```

A full set includes a signature full-body sticker, a separate standing front view, a character sheet and three separate everyday poses. The five stickers use square, transparent PNGs. The opaque sheet includes front, side and rear views, expressions, details and a palette. You also get a short character note for your next chat.

<p align="center">
  <img src="skills/milk-tea-chibi/assets/sheet.jpg" width="490" alt="Kuri character sheet with front, side and back views, expression studies and outfit swatches">
</p>

For just one image, say “Only the signature pose.” For a [group portrait](examples/friends.png), specify the left-to-right order and the interaction. For a new pose, attach your favorite `hero.png` and `standing.png`, plus the character note if available.

```text
Use $milk-tea-chibi for one more pose. Keep the expression and rendering from the hero and the body proportions from the front view. Draw both hands around a warm drink, eyes lowered toward the cup. One transparent full-body PNG.
```

## How consistent is it?

![Two clean chat runs. The hem-to-sole share changed from about 38% to about 33%.](docs/proportions.jpg)

Two independent chats used the same fictional photo and different revisions of the skill. In the first, the sweater got shorter and the legs grew longer. After adding an explicit proportion check, the second front view was closer to the example. Measurements came from a visual inspection of four points. This is a same-character demonstration. The style references inside the package already depict Kuri. New results will vary.

[Latest test output](docs/trial.jpg) · [Test details in Chinese](docs/field-notes.md) · [Usage and image credits](USAGE.md)

The sample photographs are AI-generated. Use images you have permission to share with your image service. Keep private photos out of public issues and commits.
