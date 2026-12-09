"""Astral Age Sprint — gate program (standard library only).

make.fun runs this in a sandbox with no network, no video tools,
60 seconds. It copies keyframes.jpg (the 8-still sheet of video.mp4)
to /output/entry.png and prints that path.
"""
import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.png")
shutil.copyfile(src, out)
print(out)
