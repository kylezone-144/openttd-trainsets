"""Check the deliverables, then assemble a portable source and play ZIP."""
import re
from base64 import b64decode
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from PIL import Image
from stock import ROOT, FLEET, MATCH
from lineup import frame, roster, dest, states

def package():
    assert set(roster)=={v.id for v in FLEET}
    assert len(set(v.name for v in FLEET))==len(FLEET)
    sheets=0
    for v in FLEET:
        for k in range(len(states(v))):
            sheets+=1
            for d in range(8):
                assert frame(v.id,d,k).getbbox()
    guide=(dest/"field_guide.html").read_text(encoding="utf-8")
    assert guide.count("<details ")==len(FLEET)
    assert guide.count("<figure>")==sheets
    images=re.findall(r'src="data:image/png;base64,([^"]+)"',guide)
    assert len(images)==1+len(FLEET)+sheets
    for img in images:
        with Image.open(BytesIO(b64decode(img,validate=True))) as pic:
            pic.verify()
    for p in ("lineup.png","vehicle_index.png"):
        with Image.open(dest/p) as pic:pic.verify()
    print(f"Checked {8*sheets} views, {len(images)} embedded images, {len(MATCH)} register matches.")
    repo=ROOT.parents[1]
    files=[repo/"shared/art.py",repo/"requirements.txt",repo/"SPRITE_ART.md"]
    files.extend(ROOT/name for name in (
        "README.md","SOURCES.md","fleet.txt","numbers.txt","register.txt",
        "stock.py","build.py","draw.py","lineup.py","guide.py","guide.html",
        "package.py","test_game.py","test/main.nut","test/info.nut","test/guide.cjs",
        "pennsy.nml","lang/english.lng","gfx/pennsy8.png","gfx/pennsy32.png",
        "dist/field_guide.html","dist/lineup.png","dist/vehicle_index.png",
        "keystone.py","dist/keystone_limited.png","dist/keystone_roster.png",
        "screenshots/bend.png","screenshots/crest.png","screenshots/curve1.png",
        "screenshots/drop.png","screenshots/hill1.png",
        "dist/prr_electric_lines.grf","dist/roster.csv","dist/register_1954.csv"))
    package=dest/"prr_electric_lines.zip"
    with ZipFile(package,"w",compression=ZIP_DEFLATED,compresslevel=9) as z:
        for p in files:z.write(p,p.relative_to(repo).as_posix())
    with ZipFile(package) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(files)
        for p in files:assert z.read(p.relative_to(repo).as_posix())==p.read_bytes()
    print(f"{package.name} verified. {len(files)} files, {package.stat().st_size:,} bytes.")

if __name__=="__main__":package()
