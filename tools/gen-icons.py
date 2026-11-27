"""生成「每日锻炼记录」PWA 图标：橙色底 + 深色哑铃。"""
from PIL import Image, ImageDraw

ORANGE = (255, 105, 0, 255)
INK = (20, 22, 26, 255)


def dumbbell(size: int, content: float) -> Image.Image:
    """content：哑铃总宽度占画布的比例。所有坐标以 total 为基准。"""
    scale = 4
    S = size * scale
    img = Image.new("RGBA", (S, S), ORANGE)
    d = ImageDraw.Draw(img)

    total = S * content
    cx = cy = S / 2

    def rr(x_center, y_center, w, h, radius_ratio=0.35):
        d.rounded_rectangle(
            [cx + x_center - w / 2, cy + y_center - h / 2,
             cx + x_center + w / 2, cy + y_center + h / 2],
            radius=h * radius_ratio, fill=INK,
        )

    # 手柄：贯穿两端，藏在铃片后面
    rr(0, 0, total * 0.56, total * 0.095, 0.5)

    for sign in (-1, 1):
        # 内侧卡箍
        rr(sign * total * 0.215, 0, total * 0.062, total * 0.34, 0.4)
        # 外侧铃片
        rr(sign * total * 0.292, 0, total * 0.105, total * 0.56, 0.28)

    return img.resize((size, size), Image.LANCZOS)


def main():
    import os
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "icons")
    os.makedirs(out, exist_ok=True)

    dumbbell(512, 0.68).save(os.path.join(out, "icon-512.png"))
    dumbbell(192, 0.68).save(os.path.join(out, "icon-192.png"))
    dumbbell(512, 0.54).save(os.path.join(out, "icon-maskable-512.png"))
    dumbbell(180, 0.68).save(os.path.join(out, "apple-touch-icon.png"))
    print("icons written to", out)


if __name__ == "__main__":
    main()
