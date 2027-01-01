"""Build the Pennsylvania Railroad NewGRF, indexed and RGBA art, and class index."""
import csv
import os
from pathlib import Path
import subprocess
import sys
from PIL import Image
from nml.palette import raw_palette_data
from stock import FLEET, BY_ID, ROOT, MATCH, NUMBERS
from draw import sprites
import gg1

HEADER="""// Generated from fleet.txt by build.py
grf {
    grfid: "PnE1";
    name: string(STR_NAME);
    desc: string(STR_ABOUT);
    version: 3;
    min_compatible_version: 1;
    param {
        company_paint {
            type: bool;
            name: string(STR_CC);
            desc: string(STR_CCDESC);
            def_value: 0;
        }
        keystone_red {
            type: bool;
            name: string(STR_KS_RED);
            desc: string(STR_KS_REDDESC);
            def_value: 0;
        }
    }
}
railtypetable { RAIL, ELRL }
cargotable { PASS, MAIL }
"""
LANG="""##grflangid 0x01
STR_NAME :Pennsylvania Railroad - Electric Lines
STR_ABOUT :PRR electric locomotives, multiple units and passenger cars through 1967. Includes the fictional Keystone Limited under GG1, P85 and POC70. All powered models use electrified rail.
STR_KS_RED :Tuscan red for the Keystone Limited
STR_KS_REDDESC :Use Tuscan red for the K-6 and Meridian cars. Leave off for Brunswick green. Company colours take precedence.
STR_CC :Use company colours
STR_CCDESC :Replace painted panels with your primary colour. Leave stainless steel, lamps, windows and gold lining intact.
"""

def boxes(n):
    # Half-length steps with an odd eighth placed at the rear of the unit.
    a,b=(8-n)//2,(9-n)//2
    dims=[(8,2*n+12),(2*n+6,n+15),(4*n,18),(2*n+6,n+15)]*2
    offs=[(-3,-20+a*2),(-13+b*2,-16+a),(-14+b*4,-14),(-5+a*2,-15+b),
          (-3,-20+b*2),(-13+a*2,-16+b),(-14+a*4,-14),(-5+b*2,-15+a)]
    x=1
    for (w,h),(dx,dy) in zip(dims,offs):
        yield (x,w,h,dx,dy)
        x+=w+1

def states(v):
    if v.motorcar:return ("lead","tail","inner")
    if "tail" in v.tags:return ("tail","inner")
    return ("lead",)

def make_art():
    count=sum(len(states(v)) for v in FLEET)
    red_count=sum(len(states(v)) for v in FLEET if v.keystone)
    dos=Image.new("P",(177,(count*2+red_count)*30),0)
    dos.putpalette(raw_palette_data[0])
    rgb=Image.new("RGBA",(177,(count+red_count)*30))
    red_rows={}
    row=1
    result={}
    shared={}
    originals={}
    for v in FLEET:
        for state in states(v):
            result[v.id,state]=row
            if v.keystone:
                red_index=len(red_rows)
                red_rows[v.id,state]=red_index
            frames=sprites(v,None if state=="lead" else ("tail" if state=="tail" else False))
            assert len(frames)==8
            for g,(x,w,h,_,_) in zip(frames,boxes(v.length)):
                assert (w,h)==(g.w,g.h)
                rgba=g.image(v.paint)
                p=g.image(v.paint,True)
                assert p.getextrema()[1]<215 and p.getbbox() and p.getbbox()==rgba.getbbox()
                assert not any(p.histogram()[198:206])
                rgb.paste(rgba,(x,row))
                dos.paste(p,(x,row))
                if v.keystone:
                    rgb.paste(g.image("tuscan"),(x,1+30*(count+red_index)))
                    dos.paste(g.image("tuscan",True),(x,1+30*(2*count+red_index)))
                for j,s in enumerate(g.rows):
                    for i,c in enumerate(s):
                        if c in "abcdef":p.putpixel((i,j),199+"abcdef".index(c))
                dos.paste(p,(x,row+30*count))
            if state==states(v)[0]:
                key=rgb.crop((0,row,177,row+28)).tobytes()
                shared[v.id]=originals.setdefault(key,v.id)
            row+=30
    dos.save("gfx/pennsy8.png")
    rgb.save("gfx/pennsy32.png")
    print(f"{len(FLEET)} models, {len(originals)} different purchase rows, {len(result)*8} frames per paint option")
    return result,shared,red_rows

def template(n):
    lines=[f"template prr_{n}(y) {{"]
    for x,w,h,dx,dy in boxes(n):
        lines.append(f"    [{x}, y, {w}, {h}, {dx}, {dy}]")
    return "\n".join(lines+["}",""])

def vehicle(v,rows,red_rows):
    i=v.id
    bits=[]
    for state in states(v):
        y=rows[i,state]
        g=f"im_{i}_{state}"
        paint="company_paint"
        extra_graphic=red_case=""
        if v.keystone:
            r=1+30*(len(rows)+red_rows[i,state])
            extra_graphic=f"""spriteset({g}_red, "gfx/pennsy8.png") {{ prr_{v.length}({r+30*len(rows)}) }}
alternative_sprites({g}_red, ZOOM_LEVEL_NORMAL, BIT_DEPTH_32BPP, "gfx/pennsy32.png") {{ prr_{v.length}({r}) }}
"""
            paint="company_paint ? 1 : (keystone_red * 2)"
            red_case=f"    2: {g}_red;\n"
        bits.append(f"""
spriteset({g}, "gfx/pennsy8.png") {{ prr_{v.length}({y}) }}
alternative_sprites({g}, ZOOM_LEVEL_NORMAL, BIT_DEPTH_32BPP, "gfx/pennsy32.png") {{ prr_{v.length}({y}) }}
spriteset({g}_cc, "gfx/pennsy8.png") {{ prr_{v.length}({y+len(rows)*30}) }}
{extra_graphic}switch(FEAT_TRAINS, SELF, {g}_select, {paint}) {{
    1: {g}_cc;
{red_case}    {g};
}}""")
        if i in gg1.ZOOM_IDS:
            # Empty alternatives use the normal view for the other six bearings.
            w=v.length*16
            dx=4*list(boxes(v.length))[2][3]
            for suffix,depth,delta in (("",8,0),("",32,0),("_cc",8,72*len(gg1.ZOOM_IDS))):
                line=72*gg1.ZOOM_IDS.index(i)+delta
                bits.append(f"""alternative_sprites({g}{suffix}, ZOOM_LEVEL_IN_4X, BIT_DEPTH_{depth}BPP, "gfx/gg1_{depth}.png") {{
    [] [] [0,{line},{w},72,{dx},-56] [] [] [] [128,{line},{w},72,{dx},-56] []
}}""")
    buy=f"im_{i}_{states(v)[0]}_select"
    show=buy
    if len(states(v))>1:
        show=f'show_{i}'
        cond='position_in_consist_from_end'
        branches=f'0: im_{i}_tail_select;'
        if v.motorcar:
            cond='(position_in_consist == 0) * 2 + (position_in_consist_from_end == 0)'
            branches=f'2..3: {buy};\n    1: im_{i}_tail_select;'
        bits.append(f"""switch(FEAT_TRAINS, SELF, {show}, {cond}) {{
    {branches}
    im_{i}_inner_select;
}}""")
    props=[]
    if v.parent!=i:props.append(f"variant_group: unit_{v.parent};")
    if v.cargo:props.append(f"default_cargo_type: {v.cargo};")
    if v.motorcar:props.append("misc_flags: bitmask(TRAIN_FLAG_MU);")
    if v.hp:
        props.append("engine_class: ENGINE_CLASS_ELECTRIC;")
        props.append("tractive_effort_coefficient: "+("0.26" if v.mph<=55 else "0.18")+";")
    extra="\n        ".join(props)
    effect="VISUAL_EFFECT_ELECTRIC" if v.poles else "VISUAL_EFFECT_DISABLE"
    cost=min(250,10+v.hp//155+v.mph//12+v.cap//14) if v.hp else min(250,46+v.cap+v.mph//2)
    running=min(250,16+v.hp//34+v.mph//6) if v.hp else 0
    bits.append(f"""
item(FEAT_TRAINS, unit_{i}, {i}) {{
    property {{
        name: string(STR_U{i});
        climates_available: bitmask(CLIMATE_TEMPERATE, CLIMATE_ARCTIC, CLIMATE_TROPICAL);
        introduction_date: date({v.year}, 1, 1);
        model_life: VEHICLE_NEVER_EXPIRES;
        vehicle_life: {35 if v.hp else 45};
        reliability_decay: 15;
        sprite_id: SPRITE_ID_NEW_TRAIN;
        track_type: {"ELRL" if v.hp else "RAIL"};
        power: {v.hp} hp;
        weight: {v.weight} ton;
        speed: {v.mph} mph;
        length: {v.length};
        cost_factor: {cost};
        running_cost_factor: {running};
        running_cost_base: {"RUNNING_COST_ELECTRIC" if v.hp else "RUNNING_COST_NONE"};
        visual_effect_and_powered: visual_effect_and_powered({effect}, -2, DISABLE_WAGON_POWER);
        cargo_capacity: {v.cap};
        loading_speed: {12 if v.motorcar or v.mph<=65 else 7};
        refittable_cargo_classes: bitmask();
        non_refittable_cargo_classes: bitmask();
        {extra}
    }}
    graphics {{
        purchase: {buy};
        default: {show};
    }}
}}
""")
    return "\n".join(bits)

def build():
    os.chdir(ROOT)
    for folder in ("gfx","lang","dist"):Path(folder).mkdir(exist_ok=True)
    rows,shared,red_rows=make_art()
    gg1.save(FLEET)
    src=HEADER+"".join(template(n) for n in sorted({v.length for v in FLEET}))
    src+="".join(vehicle(v,rows,red_rows) for v in FLEET)
    Path("pennsy.nml").write_text("\n".join(l.rstrip() for l in src.splitlines())+"\n",encoding="utf-8")
    Path("lang/english.lng").write_text(LANG+"".join(f"STR_U{v.id} :{v.name}\n" for v in FLEET),encoding="utf-8")
    with open("dist/roster.csv","w",newline="",encoding="utf-8-sig") as f:
        out=csv.writer(f)
        out.writerow("ID,Group ID,Section,Class,Model,Game year,Game hp,Game mph,Tonnes,Cargo,Capacity,Eighths,Body,Details,Source keys,Sprite row Y,First matching art ID,Road numbers or examples".split(","))
        for v in FLEET:
            out.writerow([v.id,v.parent,v.section,v.code,v.title,v.year,v.hp,v.mph,v.weight,v.cargo,v.cap,v.length,v.body," ".join(sorted(v.tags)),v.refs,rows[v.id,states(v)[0]],shared[v.id],NUMBERS.get(v.id,"")])
    with open("dist/register_1954.csv","w",newline="",encoding="utf-8-sig") as f:
        out=csv.writer(f)
        out.writerow(["Register section","Class or plan","Quantity listed","Normalized code","Matching game IDs","Source key"])
        for part,designation,count,code,ids in MATCH:
            out.writerow([part,designation,count,code," ".join(map(str,ids)),"C"])
    subprocess.run([sys.executable,"-m","nml.main","-c","-n","--grf","dist/prr_electric_lines.grf","pennsy.nml"],check=True)

if __name__=="__main__":build()
