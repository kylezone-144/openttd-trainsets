"""Validate the installed NewGRF in a disposable OpenTTD 15 Windows session."""
import os, re, shutil, subprocess, json
from pathlib import Path
from stock import ROOT, FLEET, BY_ID

game = Path(os.environ.get("OPENTTD_DIR", "C:/Program Files/OpenTTD"))
baseset = Path(os.environ.get("OPENGFX_TAR", Path.home()/"Documents/OpenTTD/content_download/baseset/4f474658-OpenGFX-8.0.tar"))
tmp=ROOT/".test-game"
for name in ("newgrf","ai/PennsyCheck","scripts","lang","baseset"):
    (tmp/name).mkdir(exist_ok=True, parents=True)
shutil.copy2(game/"openttd.exe",tmp/"openttd.exe")
shutil.copy2(game/"lang/english.lng",tmp/"lang")
shutil.copytree(game/"baseset",tmp/"baseset",dirs_exist_ok=True)
shutil.copy2(baseset,tmp/"baseset")
shutil.copy2(ROOT/"dist/prr_electric_lines.grf",tmp/"newgrf")
shutil.copy2(ROOT/"test/info.nut",tmp/"ai/PennsyCheck")
(tmp/"scripts/game_start.scr").write_text("start_ai PennsyCheck\n")
roster=json.dumps([[v.id,v.name,v.hp,v.cap] for v in FLEET])
template=(ROOT/"test/main.nut").read_text().replace("@@ROSTER@@",roster)
keystone=[220,221,222,223]
for paint,red,trial in [(0,0,[27,130,130,191,189]),(1,0,[45,54,45,54]),
                         (0,0,keystone),(0,1,keystone),(1,1,keystone)]:
    seats=sum(BY_ID[i].cap for i in trial)
    script=template.replace("@@CONSIST@@",json.dumps(trial)).replace("@@SEATS@@",str(seats))
    (tmp/"ai/PennsyCheck/main.nut").write_text(script)
    save=tmp/"save/autosave/exit.sav"
    if save.exists():save.replace(tmp/"previous.sav")
    (tmp/"openttd.cfg").write_text(f"""[misc]
language = english.lng
savegame_format = none
videodriver = null
sounddriver = null
musicdriver = null
[gui]
autosave_on_exit = true
[game_creation]
starting_year = 1972
map_x = 7
map_y = 7
[difficulty]
max_loan = 1000000
[economy]
inflation = false
[ai]
ai_in_multiplayer = false
[newgrf]
prr_electric_lines.grf = {paint | (red << 1)}
""")
    proc=subprocess.run([str(tmp/"openttd.exe"),"-c","openttd.cfg","-X","-x","-g","-G","42","-v","null:ticks=4800","-s","null","-m","null"],
        cwd=tmp,capture_output=True,timeout=45,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    log=proc.stdout+proc.stderr
    (tmp/f"run-{trial[0]}-{paint}-{red}.log").write_bytes(log)
    data=save.read_bytes() if save.exists() else b""
    if proc.returncode or f"PRR PASS {len(FLEET)} {seats}".encode() not in data or b"prr_electric_lines.grf1EnP" not in data:
        print(log[-1000:],re.findall(rb"PRR (?:ERR|PASS).{0,22}",data))
        raise RuntimeError(f"OpenTTD test failed for parameter {paint}, code {proc.returncode}")
    print(f"Company paint {paint}, red {red} passed. Bought and sold {len(FLEET)} models. Ran {trial}, {seats} seats, at least three tiles.")
