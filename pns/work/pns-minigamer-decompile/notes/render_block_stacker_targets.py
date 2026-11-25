"""Render a frozen sanitized DTO and numbered manual targets; no live capture."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def read_json(path: Path):
    data = path.read_bytes()
    if len(data) > 128 * 1024:
        raise ValueError("Input exceeds figure limit")
    return json.loads(data)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    snapshot, config = read_json(args.snapshot), read_json(args.config)
    targets = {entry["cell"]: (entry["number"], entry["colour"]) for entry in config["targets"]}
    if len(targets) > 3 or any(type(cell) is not int or not 1 <= cell <= 35 for cell in targets):
        raise ValueError("Invalid figure targets")
    cards = {card["cellId"]: card for card in snapshot["cards"]}
    active = set(snapshot["cells"])
    locks = {int(key): score for key, score in snapshot["lockScoreCards"].items()}
    colours = {1: "#d8222a", 2: "#eb792b", 3: "#e4cc32", 4: "#31aa4c", 5: "#38c7d2", 6: "#3983db", 7: "#9545ce", 8: "#db58ca"}
    canvas = Image.new("RGB", (580, 890), "#17202b")
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 18)
    small = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 14)
    bold = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 24)
    draw.text((20, 16), config["title"], font=bold, fill="white")
    draw.text((20, 53), "Схема по полному серверному полю; номера только здесь", font=small, fill="#b5c4d5")
    radius = 40
    for cell in range(1, 36):
        column = (cell - 1) // 7
        row = (cell - 1) % 7 - column % 2
        x = 115 + column * 1.5 * radius
        y = 160 + math.sqrt(3) * radius * (row + (column % 2) * 0.5)
        card = cards.get(cell)
        locked = card is not None and card["id"] in locks
        colour = colours[card["layers"][-1]["colour"]] if card and not locked else "#56616e" if locked else "#5d6b7c" if cell in active else "#26303c"
        polygon = [(x + radius * math.cos(i * math.pi / 3), y + radius * math.sin(i * math.pi / 3)) for i in range(6)]
        draw.polygon(polygon, fill=colour, outline="#a8b2c1" if cell in active else "#364250", width=1)
        if cell in targets:
            number, border = targets[cell]
            draw.ellipse((x - 43, y - 40, x + 43, y + 40), outline=border, width=5)
            draw.text((x, y - 5), str(number), font=bold, fill=border, anchor="mm")
            draw.text((x, y + 19), "клетка " + str(cell), font=small, fill="white", anchor="mm")
        else:
            label = str(locks[card["id"]]) if locked else str(cell)
            draw.text((x, y - 8), label, font=font, fill="white", anchor="mm")
            if card and not locked:
                draw.text((x, y + 15), "×" + str(card["layers"][-1]["count"]), font=font, fill="white", anchor="mm")
    for index, entry in enumerate(config["instructions"][:6]):
        draw.text((20, 650 + index * 32), entry["text"], font=font, fill=entry.get("colour", "white"))
    canvas.save(args.output)


if __name__ == "__main__":
    main()
