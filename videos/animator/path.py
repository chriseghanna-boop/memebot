"""Makes hops.js: the parkour course, shared by the picture (scenes.js) and the sound (effects.py). Run once: python path.py"""
import json, random
from pathlib import Path
r = random.Random(11); kinds = ["one", "plank", "two", "glass", "pillar", "wool", "gold", "brick"]; N = []; x, y, z, t = 0., 15, 4., -1.2; i = 0; last = ""
while t < 62:
    k = "island" if i % 9 == 4 else "slime" if i % 13 == 8 else r.choice([q for q in kinds if q != last]); L = 1.3 if k == "island" else .28
    air = .98 if k == "slime" else .5; run = .4 if k == "island" else .03 if k == "slime" else .13
    N.append(dict(kind=k, x=x, y=y, z=z, t=round(t, 3), run=run, air=air, L=L, h=3. if k == "slime" else 1.2)); last = k
    d = (5 if k == "slime" else r.choice([3, 4, 4])) + (1 if k == "island" or (i + 1) % 9 == 4 else 0); dx = r.choice([-2, -1, -1, 0, 1, 1, 2]); dx = -abs(dx) if x > 5 else abs(dx) if x < -5 else dx
    dy = 2 if k == "slime" else r.choice([-1, 0, 0, 1]); dy = -1 if y > 19 else 1 if y < 13 else dy
    x += dx; y += dy; z += d; t += run + air; i += 1
Path(__file__).with_name("hops.js").write_text("const HOPS=" + json.dumps(N) + ";\n"); print(len(N), "hops,", z, "blocks")
