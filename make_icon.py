# Builds a multi-size, high-quality app.ico from a PNG (needs: pip install pillow)
import sys
from PIL import Image, ImageFilter

src_path = sys.argv[1] if len(sys.argv) > 1 else "AppIcon.scale-200.png"
out_path = sys.argv[2] if len(sys.argv) > 2 else "app.ico"

src = Image.open(src_path).convert("RGBA")
print(f"Source: {src.width}x{src.height}")
if max(src.size) < 256:
    print("WARNING: source is smaller than 256 px, the 256 px icon will be upscaled "
          "(use a 512 px or 1024 px PNG for a fully sharp icon).")

# square canvas, transparent padding (no stretching)
side = max(src.size)
canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
canvas.paste(src, ((side - src.width) // 2, (side - src.height) // 2))

# work from a large master so every size is downscaled (sharp), never upscaled twice
MASTER = max(side, 1024)
master = canvas if side == MASTER else canvas.resize((MASTER, MASTER), Image.LANCZOS)

sizes = [256, 128, 96, 64, 48, 40, 32, 24, 20, 16]
frames = []
for s in sizes:
    f = master.resize((s, s), Image.LANCZOS, reducing_gap=None)
    if s <= 48:                      # small sizes: a touch of sharpening keeps edges crisp
        f = f.filter(ImageFilter.UnsharpMask(radius=0.6, percent=60, threshold=0))
    frames.append(f)

frames[0].save(out_path, format="ICO", sizes=[(s, s) for s in sizes],
               append_images=frames[1:])

with Image.open(out_path) as ico:
    print("Saved", out_path, "with sizes:", sorted(ico.info.get("sizes", [])))
