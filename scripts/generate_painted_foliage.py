import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter

random.seed(33)


def lerp(a, b, t):
    return a + (b - a) * t


def lerp_color(c1, c2, t, alpha=255):
    return (
        int(lerp(c1[0], c2[0], t)),
        int(lerp(c1[1], c2[1], t)),
        int(lerp(c1[2], c2[2], t)),
        int(alpha),
    )


def draw_painterly_leaf(draw, cx, cy, length, width, angle_deg, base_col, mid_col, tip_col):
    """Draws a single stylized leaf with layered painterly brushstrokes and a center vein."""
    rad = math.radians(angle_deg)
    cos_a, sin_a = math.cos(rad), math.sin(rad)

    def to_world(u, v):
        x = u * length
        y = v * width * math.sin(u * math.pi) ** 0.75
        return (cx + x * cos_a - y * sin_a, cy + x * sin_a + y * cos_a)

    # 1. Base silhouette polygon (crisp stylized shape)
    steps = 18
    left_pts = [to_world(i / steps, -1.0) for i in range(steps + 1)]
    right_pts = [to_world(i / steps, 1.0) for i in range(steps, -1, -1)]
    draw.polygon(left_pts + right_pts, fill=base_col + (255,))

    # 2. Layered painterly brush strokes (cool dark base -> vibrant mid -> warm sunlit tip)
    for _ in range(36):
        u0 = random.uniform(0.05, 0.85)
        u1 = min(0.98, u0 + random.uniform(0.12, 0.28))
        v_off = random.uniform(-0.65, 0.65)
        stroke_w = random.uniform(0.18, 0.42)

        t = (u0 + u1) * 0.5
        if t < 0.5:
            col = lerp_color(base_col, mid_col, t * 2.0, alpha=random.randint(150, 220))
        else:
            col = lerp_color(mid_col, tip_col, (t - 0.5) * 2.0, alpha=random.randint(160, 230))

        col = (
            max(0, min(255, col[0] + random.randint(-10, 12))),
            max(0, min(255, col[1] + random.randint(-10, 12))),
            max(0, min(255, col[2] + random.randint(-8, 10))),
            col[3],
        )

        pts = [
            to_world(u0, max(-0.95, v_off - stroke_w)),
            to_world(u1, max(-0.95, v_off - stroke_w * 0.6)),
            to_world(u1, min(0.95, v_off + stroke_w * 0.6)),
            to_world(u0, min(0.95, v_off + stroke_w)),
        ]
        draw.polygon(pts, fill=col)

    # 3. Painted center midrib & subtle side veins
    vein_col = lerp_color(tip_col, (235, 245, 190), 0.35, alpha=165)
    mid_pts = [to_world(i / 10.0, 0.0) for i in range(1, 10)]
    draw.line(mid_pts, fill=vein_col, width=max(2, int(width * 0.06)))

    for u_v in (0.25, 0.45, 0.65):
        p_start = to_world(u_v, 0.0)
        p_left = to_world(min(0.92, u_v + 0.16), -0.65)
        p_right = to_world(min(0.92, u_v + 0.16), 0.65)
        draw.line([p_start, p_left], fill=vein_col[:3] + (110,), width=max(1, int(width * 0.035)))
        draw.line([p_start, p_right], fill=vein_col[:3] + (110,), width=max(1, int(width * 0.035)))


def generate_foliage_cluster(path="painted_foliage_leaf.png", size=512):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    base_col = (26, 72, 48)
    mid_col = (64, 138, 62)
    tip_col = (158, 206, 88)

    leaves = [
        (size * 0.50, size * 0.88, size * 0.62, size * 0.12, -135),
        (size * 0.50, size * 0.88, size * 0.62, size * 0.12, -45),
        (size * 0.50, size * 0.86, size * 0.72, size * 0.13, -115),
        (size * 0.50, size * 0.86, size * 0.72, size * 0.13, -65),
        (size * 0.50, size * 0.84, size * 0.78, size * 0.14, -98),
        (size * 0.50, size * 0.84, size * 0.78, size * 0.14, -82),
        (size * 0.50, size * 0.86, size * 0.82, size * 0.15, -90),
    ]
    for cx, cy, length, width, angle in leaves:
        draw_painterly_leaf(draw, cx, cy, length, width, angle, base_col, mid_col, tip_col)

    img.save(path)
    print(f"Saved {path}")


def generate_grass_tuft(path="painted_grass_tuft.png", size=512):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    base_col = (24, 66, 42)
    mid_col = (74, 146, 60)
    tip_col = (178, 214, 92)

    for i in range(11):
        cx = size * (0.28 + 0.44 * (i / 10.0)) + random.uniform(-12, 12)
        cy = size * 0.96
        length = size * random.uniform(0.55, 0.88)
        width = size * random.uniform(0.035, 0.055)
        angle = -90 + (i - 5) * 6.5 + random.uniform(-4, 4)
        draw_painterly_leaf(draw, cx, cy, length, width, angle, base_col, mid_col, tip_col)

    img.save(path)
    print(f"Saved {path}")


def generate_blossom_petal(path="painted_blossom_petal.png", size=256):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    cx, cy = size * 0.5, size * 0.82
    length = size * 0.68
    width = size * 0.34

    pts = []
    steps = 24
    for i in range(steps + 1):
        u = i / steps
        notch = 0.08 * math.exp(-((u - 1.0) / 0.12) ** 2)
        y = cy - (u - notch) * length
        w = width * math.sin(u * math.pi) ** 0.65 * (0.55 + 0.45 * u)
        pts.append((cx - w, y))
    for i in range(steps, -1, -1):
        u = i / steps
        notch = 0.08 * math.exp(-((u - 1.0) / 0.12) ** 2)
        y = cy - (u - notch) * length
        w = width * math.sin(u * math.pi) ** 0.65 * (0.55 + 0.45 * u)
        pts.append((cx + w, y))

    base_pink = (218, 118, 148)
    mid_pink = (248, 178, 200)
    tip_pink = (255, 232, 240)

    draw.polygon(pts, fill=mid_pink + (255,))

    for _ in range(28):
        u = random.uniform(0.08, 0.88)
        col = lerp_color(base_pink, tip_pink, u, alpha=random.randint(130, 210))
        rx = width * 0.35 * random.uniform(0.4, 1.0)
        ry = length * 0.16 * random.uniform(0.5, 1.1)
        px = cx + random.uniform(-width * 0.45, width * 0.45) * math.sin(u * math.pi)
        py = cy - u * length
        draw.ellipse([px - rx, py - ry, px + rx, py + ry], fill=col)

    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(radius=1.0))
    img.putalpha(mask)

    img.save(path)
    print(f"Saved {path}")


if __name__ == "__main__":
    out_dir = os.path.join(os.getcwd(), "painted_textures")
    os.makedirs(out_dir, exist_ok=True)
    generate_foliage_cluster(os.path.join(out_dir, "painted_foliage_leaf.png"))
    generate_grass_tuft(os.path.join(out_dir, "painted_grass_tuft.png"))
    generate_blossom_petal(os.path.join(out_dir, "painted_blossom_petal.png"))
