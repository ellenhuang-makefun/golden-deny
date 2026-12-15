import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
source = os.path.join(here, "golden.png")
outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(outdir, exist_ok=True)
target = os.path.join(outdir, "entry.png")
shutil.copyfile(source, target)
print(target)
