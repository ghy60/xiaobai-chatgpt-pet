"""Build a nine-state Line Dog sprite sheet for ChatGPT Pets from pinned GIFs."""

import argparse
import hashlib
import json
from io import BytesIO
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

from PIL import Image

CELL_WIDTH, CELL_HEIGHT = 192, 208
COLUMNS = 8
BASELINE = 191
FRAME_COUNTS = (6, 8, 8, 4, 5, 8, 6, 6, 6)
RECIPES = {"xiaobai": "actions.json", "golden": "actions-golden.json"}


def read_source(row, upstream, assets_dir):
    path = row["file"]
    if assets_dir:
        data = (assets_dir / path).read_bytes()
    else:
        with urlopen(f"{upstream}/{path}", timeout=30) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != row["sha256"]:
        raise ValueError(f"Source checksum mismatch: {path}")
    return data


def compose_row(data, row):
    with Image.open(BytesIO(data)) as gif:
        frames = []
        for index in row["frames"]:
            gif.seek(index)
            frames.append(gif.convert("RGBA"))

    # One crop and scale for the entire row preserve the jump and footwork.
    boxes = [frame.getchannel("A").getbbox() for frame in frames]
    if any(box is None for box in boxes):
        raise ValueError(f"Empty frame in {row['state']}")
    left = min(box[0] for box in boxes)
    top = min(box[1] for box in boxes)
    right = max(box[2] for box in boxes)
    bottom = max(box[3] for box in boxes)
    width, height = right - left, bottom - top
    max_width, max_height = row["fit"]
    scale = min(max_width / width, max_height / height)
    size = (round(width * scale), round(height * scale))
    position = ((CELL_WIDTH - size[0]) // 2, BASELINE - size[1])
    cells = []
    for frame in frames:
        sprite = frame.crop((left, top, right, bottom)).resize(size, Image.Resampling.LANCZOS)
        cell = Image.new("RGBA", (CELL_WIDTH, CELL_HEIGHT))
        cell.alpha_composite(sprite, position)
        cells.append(cell)
    return cells


def build(assets_dir, output_dir, pet="xiaobai"):
    recipe = json.loads(Path(__file__).with_name(RECIPES[pet]).read_text(encoding="utf-8"))
    rows = recipe["actions"]
    if tuple(len(row["frames"]) for row in rows) != FRAME_COUNTS:
        raise ValueError("The pet needs 57 frames across its nine states.")
    atlas = Image.new("RGBA", (COLUMNS * CELL_WIDTH, len(rows) * CELL_HEIGHT))
    preview_frames = []
    durations = []
    for row_number, row in enumerate(rows):
        data = read_source(row, recipe["source_base"], assets_dir)
        for column, cell in enumerate(compose_row(data, row)):
            atlas.alpha_composite(cell, (column * CELL_WIDTH, row_number * CELL_HEIGHT))
            background = Image.new("RGB", cell.size, "#faf8ef")
            background.paste(cell, mask=cell.getchannel("A"))
            preview_frames.append(background)
        durations.extend(row["durations_ms"])
    # PNG compressors may differ by platform. Validate the actual RGBA pixels.
    digest = hashlib.sha256(atlas.tobytes()).hexdigest()
    if digest != recipe["rgba_sha256"]:
        raise ValueError(f"Sprite pixels differ from the verified pet: {digest}")
    output_dir.mkdir(parents=True, exist_ok=True)
    png, gif = BytesIO(), BytesIO()
    atlas.save(png, format="PNG")
    preview_frames[0].save(gif, format="GIF", save_all=True, append_images=preview_frames[1:],
                           duration=durations, loop=0, disposal=2)
    for name, content in (("spritesheet.png", png), ("preview.gif", gif)):
        temporary = None
        try:
            with NamedTemporaryFile(dir=output_dir, delete=False) as target:
                temporary = Path(target.name)
                target.write(content.getbuffer())
            temporary.replace(output_dir / name)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    print(f"Built 9 states, 57 frames: {output_dir / 'spritesheet.png'}")
    print(f"RGBA SHA-256: {digest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pet", choices=RECIPES, default="xiaobai", help="Pet to build (default: xiaobai)")
    parser.add_argument("--assets-dir", type=Path, help="Local copy of the upstream assets/gif directory")
    parser.add_argument("--output-dir", type=Path, help="Override the pet's default output directory")
    args = parser.parse_args()
    default_output = Path("dist") if args.pet == "xiaobai" else Path("dist") / args.pet
    build(args.assets_dir, args.output_dir or default_output, args.pet)
