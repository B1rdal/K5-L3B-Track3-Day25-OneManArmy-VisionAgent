"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    dimensions = (img_w, img_h, img_w, img_h)
    return [round(value * dimension / 1000) for value, dimension in zip(box, dimensions)]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")

    draw = ImageDraw.Draw(image)
    width, height = image.size
    stroke = max(3, round(min(width, height) / 180))
    font = ImageFont.load_default(size=max(12, stroke * 4))
    labels = []
    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if box is None:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, width, height)
        rect = (min(x1, width - 1), min(y1, height - 1), min(x2, width - 1), min(y2, height - 1))
        line_width = stroke * 2 if label == "GOLD" else stroke
        draw.rectangle(rect, outline=color, width=line_width)
        label_y = y1 - stroke if label == "GOLD" else y1 + stroke
        anchor = "lb" if label == "GOLD" and y1 >= font.size + stroke else "lt"
        if label == "GOLD" and anchor == "lt":
            label_y = y1 + font.size + stroke * 2
        labels.append(((rect[0] + stroke, label_y), label, color, anchor))

    for position, label, color, anchor in labels:
        draw.text(position, label, fill=color, font=font, anchor=anchor, stroke_width=1, stroke_fill="black")

    if caption:
        position = (stroke, stroke)
        bounds = draw.textbbox(position, caption, font=font)
        x1, y1, x2, y2 = bounds
        draw.rectangle((x1 - 2, y1 - 2, x2 + 2, y2 + 2), fill="black")
        draw.text(position, caption, fill="white", font=font)

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path, format="PNG")
    return out_path
