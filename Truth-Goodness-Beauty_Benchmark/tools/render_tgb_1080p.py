# -*- coding: utf-8 -*-
"""
Truth-Goodness-Beauty_Benchmark · 1080p 渲染图生成器
「美」的实证：不是装饰，是十秒内看懂「做什么、凭什么可信」。

设计规格：
  画布 1920x1080（1080p 全高清）
  深海蓝 → 玄黑渐变底（与官网「数字圣殿」调性一致）
  翡翠绿为主体光（真/Truth），旧金为礼仪光（善/Goodness），月白为精神光（美/Beauty）
  无外部依赖、无外部字体 —— 离线可重现
"""
import os
import sys
import math
import hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
VOID = (3, 8, 15)
DEEP = (6, 21, 37)
INK = (233, 241, 248)
DIM = (155, 176, 196)
FAINT = (108, 130, 152)
JADE = (29, 158, 117)
JADE_LIT = (62, 207, 160)
GOLD = (217, 178, 106)
GOLD_LIT = (242, 217, 164)

FONT_SERIF = r"C:\Windows\Fonts\simkai.ttf"      # 楷体 —— 中文终稿
FONT_SANS = r"C:\Windows\Fonts\msyh.ttc"        # 微软雅黑 —— 中文正文
FONT_EN = r"C:\Windows\Fonts\georgia.ttf"        # Georgia —— 英文终稿
FONT_EN_FALLBACK = r"C:\Windows\Fonts\times.ttf"

CREED_ZH = [
    "格物、致知、静心、诚意、修身、齐家；",
    "创建真善美意识，推动能量流转。",
    "实事求是，设计海洋家园，造福众生。",
]
CREED_EN = (
    "Investigate things, extend knowledge, calm the mind, be sincere, cultivate oneself, "
    "and harmonize the ecosystem. Create Truth, Goodness, and Beauty; drive the flow of energy. "
    "Seek truth from facts, design our ocean homeland, and benefit all beings."
)

PILLARS = [
    ("真", "TRUTH", JADE_LIT, "512 项物理断言验证包", "一键复现，EXIT=0"),
    ("善", "GOODNESS", GOLD_LIT, "生态消浪 · 柔性稳载", "结论级指标，公开可核"),
    ("美", "BEAUTY", (226, 236, 246), "首屏视觉秩序", "十秒看懂，可被感知"),
]


def load_font(path, size, fallback=None):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        if fallback:
            return ImageFont.truetype(fallback, size)
        return ImageFont.load_default()


def gradient_bg():
    """深海蓝 → 玄黑径向渐变 + 中心极光。"""
    img = Image.new("RGB", (W, H), VOID)
    px = img.load()
    cx, cy = W // 2, int(H * 0.42)
    maxd = math.hypot(W * 0.62, H * 0.72)
    # 逐行生成，垂直方向叠加，降低开销
    for y in range(H):
        fy = y / H
        for x in range(0, W, 4):
            d = math.hypot((x - cx) / maxd, (y - cy) / maxd)
            t = max(0.0, 1.0 - d)
            aurora = (t ** 2.4) * 46
            glow = max(0.0, 1.0 - math.hypot(x - cx, y - int(H * 0.18)) / (H * 0.72))
            aurora += (glow ** 3) * 26
            r = VOID[0] + int(aurora * 0.16) + int(fy * 0)
            g = VOID[1] + int(aurora * 0.46)
            b = VOID[2] + int(aurora * 0.62)
            r = min(255, r + int(6 * (1 - fy)))
            g = min(255, g + int(16 * (1 - fy)))
            b = min(255, b + int(30 * (1 - fy)))
            for k in range(4):
                if x + k < W:
                    px[x + k, y] = (r, g, b)
    return img


def add_rings(img):
    """穹顶弧线与刻度 —— 与官网 dome-arc 同构的秩序感。"""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx = W // 2
    base = int(H * 1.02)
    for i, (rx, ry, alpha) in enumerate([(880, 780, 62), (760, 690, 40), (640, 600, 26)]):
        d.arc([cx - rx, base - ry, cx + rx, base + ry], 200, 340,
              fill=GOLD + (alpha,), width=2)
    # 顶部刻度
    for i in range(24):
        a = math.radians(200 + i * (140 / 23))
        r1, r2 = 830, 830 + (26 if i % 6 == 0 else 13)
        x1, y1 = cx + r1 * math.cos(a), base - r1 * math.sin(a)
        x2, y2 = cx + r2 * math.cos(a), base - r2 * math.sin(a)
        d.line([x1, y1, x2, y2], fill=(201, 214, 226, 52), width=2)
    layer = layer.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(layer) if img.mode == "RGBA" else img.paste(
        Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"), (0, 0))


def centered(draw, y, text, font, fill, spacing=0):
    """按字形宽度居中绘制，支持字间距。"""
    widths = []
    for ch in text:
        bb = draw.textbbox((0, 0), ch, font=font)
        widths.append(bb[2] - bb[0])
    total = sum(widths) + spacing * max(0, len(text) - 1)
    x = (W - total) / 2
    for ch, wch in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += wch + spacing
    return total


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out_dir, exist_ok=True)

    img = gradient_bg().convert("RGBA")
    add_rings(img)
    d = ImageDraw.Draw(img)

    f_kicker = load_font(FONT_SANS, 22)
    f_zh = load_font(FONT_SERIF, 66)
    f_zh2 = load_font(FONT_SERIF, 58)
    f_en = load_font(FONT_EN, 26, FONT_EN_FALLBACK)
    f_en2 = load_font(FONT_EN, 30, FONT_EN_FALLBACK)
    f_pill = load_font(FONT_SERIF, 96)
    f_pill_en = load_font(FONT_SANS, 21)
    f_pill_desc = load_font(FONT_SANS, 23)
    f_pill_sub = load_font(FONT_SANS, 19)
    f_foot = load_font(FONT_SANS, 19)

    # ── 顶部眉标 ──
    y = 66
    centered(d, y, "SINO SFT  ·  TRUTH  ·  GOODNESS  ·  BEAUTY", f_kicker,
             (217, 178, 106, 210), spacing=6)

    # 分隔细线
    d.line([(W // 2 - 150, y + 42), (W // 2 + 150, y + 42)], fill=GOLD + (120,), width=1)

    # ── 中文终稿（主体）──
    y = 152
    for i, line in enumerate(CREED_ZH):
        f = f_zh if i == 1 else f_zh2
        color = GOLD_LIT + (255,) if i == 1 else (245, 249, 253, 255)
        centered(d, y, line, f, color, spacing=14 if i != 1 else 18)
        y += 88 if i != 1 else 96

    # 英文终稿
    y += 34
    # 英文换行（按语义断句）
    en_lines = [
        "Investigate things, extend knowledge, calm the mind, be sincere,",
        "cultivate oneself, and harmonize the ecosystem. Create Truth, Goodness, and Beauty;",
        "drive the flow of energy. Seek truth from facts, design our ocean homeland,",
        "and benefit all beings.",
    ]
    for ln in en_lines:
        centered(d, y, ln, f_en, (198, 214, 230, 225), spacing=1)
        y += 40

    # ── 三柱：真 / 善 / 美 ──
    y += 58
    box_w, box_h, gap = 470, 224, 40
    total_w = box_w * 3 + gap * 2
    x0 = (W - total_w) // 2
    for i, (zh, en, color, d1, d2) in enumerate(PILLARS):
        bx = x0 + i * (box_w + gap)
        # 卡片底
        card = Image.new("RGBA", (box_w, box_h), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([0, 0, box_w - 1, box_h - 1], radius=3,
                             fill=(8, 20, 34, 205), outline=color + (110,), width=2)
        cd.line([(0, 0), (box_w - 1, 0)], fill=color + (215,), width=3)
        img.alpha_composite(card, (bx, y))
        cd = ImageDraw.Draw(img)
        # 汉字大字
        cd.text((bx + 32, y + 14), zh, font=f_pill, fill=color + (255,))
        # 英文名
        cd.text((bx + 150, y + 62), en, font=f_pill_en, fill=color + (200,))
        # 描述
        cd.text((bx + 32, y + 130), d1, font=f_pill_desc, fill=INK + (240,))
        cd.text((bx + 32, y + 172), d2, font=f_pill_sub, fill=(150, 172, 194, 235))
        # 序号
        cd.text((bx + box_w - 54, y + 24), f"0{i+1}", font=f_pill_sub,
                fill=color + (150,))

    # ── 页脚 ──
    fy = H - 86
    d.line([(W // 2 - 420, fy - 26), (W // 2 + 420, fy - 26)],
           fill=(201, 214, 226, 46), width=1)
    centered(d, fy, "512 项物理断言验证包（一键复现，EXIT=0）  ·  Apache-2.0",
             f_foot, (160, 182, 204, 225), spacing=1)
    centered(d, fy + 34, "sinoshop-open.github.io/webpage", f_foot,
             (120, 142, 166, 215), spacing=2)

    # ── 落盘 ──
    out = os.path.join(out_dir, "Truth-Goodness-Beauty_1080p.png")
    img.convert("RGB").save(out, "PNG", optimize=True)
    b = open(out, "rb").read()
    print("OUT:", out)
    print("SIZE:", len(b), "bytes")
    print("SHA256:", hashlib.sha256(b).hexdigest())
    print("DIMS: 1920x1080 (1080p)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
