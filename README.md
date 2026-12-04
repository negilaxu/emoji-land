# Emoji Land

Generate emoji landscapes using 2D Perlin noise. Each cell is represented by an emoji, creating a randomized terrain map.

## Requirements

- Python 3
- **`noise`** — provides `pnoise2`, which generates the Perlin noise used to shape the landscape.
- **`termcolor`** — colors the interactive prompts and input feedback in the terminal.

```bash
python -m pip install noise termcolor
```

## Generate a landscape

From the project directory, run:

```bash
python generate_land.py
```

## Save landscapes to files
```bash
python save_to_file.py
```

## Preview
![Preview of a landscape generated from `outputs/emoji-land-250.txt`](assets/preview.png)

## Project structure

```text
emoji-land/
├── assets/           # README images
├── outputs/          # Generated landscape files
├── generate_land.py  # Interactive landscape generator
├── save_to_file.py   # Generates and saves multiple landscapes
└── README.md
