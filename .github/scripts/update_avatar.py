import base64, io, os, re, urllib.request
from PIL import Image, ImageDraw

user = os.environ.get("GITHUB_REPOSITORY_OWNER", "amirreza0sh")
url = f"https://github.com/{user}.png?size=336"
with urllib.request.urlopen(url, timeout=30) as response:
    im = Image.open(io.BytesIO(response.read())).convert("RGBA")

# Crop to a circle
im = im.resize((336, 336), Image.LANCZOS)
mask = Image.new("L", (1344, 1344), 0)
ImageDraw.Draw(mask).ellipse((0, 0, 1343, 1343), fill=255)
im.putalpha(mask.resize((336, 336), Image.LANCZOS))

buffer = io.BytesIO()
im.save(buffer, "PNG")
data = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()

for name in ("Avatar-dark.svg", "Avatar-light.svg"):
    with open(name, encoding="utf-8") as f:
        svg = f.read()
    new, count = re.subn(r'data:image/\w+;base64,[^"]+', lambda m: data, svg)
    if count != 1:
        raise SystemExit(f"{name}: expected 1 avatar image, found {count}")
    with open(name, "w", encoding="utf-8") as f:
        f.write(new)
    print("updated", name)
