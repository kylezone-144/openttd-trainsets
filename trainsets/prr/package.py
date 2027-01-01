"""Check the deliverables, then assemble a portable source and play ZIP."""
import re
from base64 import b64decode
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from PIL import Image
from stock import ROOT, FLEET, MATCH
from lineup import frame, roster, dest, states
from profiles import ZOOM_IDS,zoom_side
from gallery import gallery, archive, SIZES, CUTOUTS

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
    assert len(images)==1+len(FLEET)+sheets+len(ZOOM_IDS)
    for i in ZOOM_IDS:
        for d in (2,6):
            side=zoom_side(i,d)
            assert side.getbbox() and side.size==tuple(n*4 for n in frame(i,d).size)
    for img in images:
        with Image.open(BytesIO(b64decode(img,validate=True))) as pic:
            pic.verify()
    for p in ("lineup.png","vehicle_index.png","p5_family.png","p5b_detail.png","electric_profiles.png"):
        with Image.open(dest/p) as pic:pic.verify()
    assert CUTOUTS.keys()==set(ZOOM_IDS)
    with ZipFile(archive) as z:
        assert set(z.namelist())==SIZES.keys()
        for path,size in SIZES.items():
            assert z.read(path)==(gallery/path).read_bytes()
            with Image.open(gallery/path) as pic:
                assert pic.size==size
                pic.verify()
        for i,name in CUTOUTS.items():
            with Image.open(gallery/"sprites"/(name+".png")) as pic:
                src=zoom_side(i)
                assert pic.mode=="RGBA" and pic.tobytes()==src.resize(pic.size,Image.Resampling.NEAREST).tobytes()
    print(f"Checked {8*sheets} views, {len(images)} embedded images, {len(MATCH)} register matches.")
    repo=ROOT.parents[1]
    files=[repo/"shared/art.py",repo/"requirements.txt",repo/"SPRITE_ART.md"]
    files.extend([ROOT/"gallery.py",gallery/"README.md",archive])
    files.extend(gallery/path for path in SIZES)
    files.extend(ROOT/name for name in (
        "README.md","SOURCES.md","fleet.txt","numbers.txt","register.txt",
        "stock.py","build.py","draw.py","lineup.py","guide.py","guide.html",
        "electrics.py","gg1.py","profiles.py","gfx/gg1_8.png","gfx/gg1_32.png","gfx/profiles_v2.png",
        "dist/p5_family.png","dist/p5b_detail.png","dist/electric_profiles.png",
        "research/README.md","research/catalog.py","research/catalog.html","dist/expansion.html",
        "research/steam.csv","research/diesel.csv","research/freight.csv","research/firs.csv",
        "research/profiles.csv","test/catalog.cjs",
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
