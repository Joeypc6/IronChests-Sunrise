"""Renders the listing icon (icon.png, 512x512): the Iron Chest's 1.7 model (ModelChest) in its own texture, seen as
an item in a GUI (from above, front-left), with flat face shading. Pixel-crisp (nearest texel), transparent background.

Run from the mod folder: python tools/make_icon.py [model texture name, default ironchest] [out]
"""

import math
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cube(tex_u, tex_v, origin, size, pivot):
    """ModelPart.Cube's six faces: (4 corners in texels, 4 uvs in texels, face name), as vanilla bakes them."""
    x0, y0, z0 = origin
    dx, dy, dz = size
    x1, y1, z1 = x0 + dx, y0 + dy, z0 + dz
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    u0, u1, u2, u3, u4, u5 = tex_u, tex_u + dz, tex_u + dz + dx, tex_u + dz + dx + dx, tex_u + dz + dx + dz, tex_u + dz + dx + dz + dx
    w0, w1, w2 = tex_v, tex_v + dz, tex_v + dz + dy
    faces = [
        ([5, 4, 0, 1], (u1, w0, u2, w1), "down"),
        ([2, 3, 7, 6], (u2, w1, u3, w0), "up"),
        ([0, 4, 7, 3], (u0, w1, u1, w2), "west"),
        ([1, 0, 3, 2], (u1, w1, u2, w2), "north"),
        ([5, 1, 2, 6], (u2, w1, u4, w2), "east"),
        ([4, 5, 6, 7], (u4, w1, u5, w2), "south"),
    ]
    out = []
    for idx, (a, b, c, d), name in faces:
        uvs = [(c, b), (a, b), (a, d), (c, d)]
        pts = [tuple(v[i][k] + pivot[k] for k in range(3)) for i in idx]
        out.append((pts, uvs, name))
    return out


def model_quads():
    parts = [((0, 19), (0, 0, 0), (14, 10, 14), (1, 6, 1)), ((0, 0), (0, -5, -14), (14, 5, 14), (1, 7, 15)),
             ((0, 0), (-1, -2, -15), (2, 4, 1), (8, 7, 15))]
    quads = []
    for (tu, tv), o, s, p in parts:
        for pts, uvs, name in cube(tu, tv, o, s, p):
            # The renderer's frame: translate(0, 1, 1), scale(1, -1, -1); texels to blocks.
            world = [(x / 16.0, 1 - y / 16.0, 1 - z / 16.0) for x, y, z in pts]
            quads.append((world, uvs))
    return quads


def render(texture, size=512):
    tex = np.asarray(Image.open(texture).convert("RGBA")).astype(np.float32)
    th, tw = tex.shape[:2]
    img = np.zeros((size, size, 4), np.float32)
    depth = np.full((size, size), np.inf)
    yaw, pitch = math.radians(-135), math.radians(-30)  # front (south) to the lower left, east to the right

    def view(p):
        x, y, z = p[0] - 0.5, p[1] - 0.45, p[2] - 0.5
        x, z = x * math.cos(yaw) - z * math.sin(yaw), x * math.sin(yaw) + z * math.cos(yaw)
        y, z = y * math.cos(pitch) - z * math.sin(pitch), y * math.sin(pitch) + z * math.cos(pitch)
        s = size * 0.62
        return (size / 2 + x * s, size / 2 - y * s, z)

    for world, uvs in model_quads():
        a, b, c = np.array(world[0]), np.array(world[1]), np.array(world[2])
        n = np.cross(b - a, c - a)
        n = n / (np.linalg.norm(n) or 1)
        shade = 0.55 + 0.45 * max(0.0, float(np.dot(n, np.array([0.3, 1.0, 0.6]) / np.linalg.norm([0.3, 1.0, 0.6]))))
        pts = [view(p) for p in world]
        # Two triangles (0,1,2) and (0,2,3), barycentric fill.
        for tri in ((0, 1, 2), (0, 2, 3)):
            P = [pts[i] for i in tri]
            T = [uvs[i] for i in tri]
            xs = [p[0] for p in P]
            ys = [p[1] for p in P]
            x0, x1 = max(0, int(min(xs))), min(size - 1, int(max(xs)) + 1)
            y0, y1 = max(0, int(min(ys))), min(size - 1, int(max(ys)) + 1)
            (ax, ay, az), (bx, by, bz), (cx, cy, cz) = P
            den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(den) < 1e-9:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            l1 = ((by - cy) * (gx - cx) + (cx - bx) * (gy - cy)) / den
            l2 = ((cy - ay) * (gx - cx) + (ax - cx) * (gy - cy)) / den
            l3 = 1 - l1 - l2
            inside = (l1 >= -1e-6) & (l2 >= -1e-6) & (l3 >= -1e-6)
            z = l1 * az + l2 * bz + l3 * cz
            u = l1 * T[0][0] + l2 * T[1][0] + l3 * T[2][0]
            v = l1 * T[0][1] + l2 * T[1][1] + l3 * T[2][1]
            tu = np.clip((u * tw / 64.0).astype(int), 0, tw - 1)
            tv = np.clip((v * th / 64.0).astype(int), 0, th - 1)
            col = tex[tv, tu]
            sub = depth[y0:y1 + 1, x0:x1 + 1]
            ok = inside & (z < sub) & (col[..., 3] > 25)
            sub[ok] = z[ok]
            c = col.copy()
            c[..., :3] *= shade
            img[y0:y1 + 1, x0:x1 + 1][ok] = c[ok]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGBA")


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "ironchest"
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "icon.png")
    render(os.path.join(HERE, "orig", "ironchest", "textures", "model", f"{name}.png")).save(out)
    print(out)
