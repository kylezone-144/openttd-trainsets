"""Validate the PRR expansion research and export a standalone searchable catalog."""
import csv
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
dest = root.parent / "dist" / "expansion.html"
economies = {"Temperate Basic":18, "Arctic Basic":19, "Tropic Basic":19,
             "Steeltown":62, "In A Hot Country":29}

def build():
    data = {}
    for key in ("firs","freight","steam","diesel","profiles"):
        with (root / (key+".csv")).open(encoding="utf-8-sig", newline="") as f:
            data[key] = list(csv.reader(f))
        assert all(len(row)==len(data[key][0]) for row in data[key])
    sources = {}
    for line in (root/"README.md").read_text(encoding="utf-8").splitlines():
        key = re.match(r"^- \*\*([A-Z]+)\*\*",line)
        if key:
            sources[key[1]] = re.findall(r"\[([^\]]+)\]\((https://[^\)]+)\)",line)
            assert sources[key[1]]
    for key in ("steam","diesel","firs","freight"):
        for row in data[key][1:]:
            assert set(row[-1].split()) <= sources.keys(), row
    cars = data["freight"][1:]
    assert sum(bool(x[4]) for x in cars)==140
    for name,total in {"Hopper":71756,"Box":66099,"Gondola":41726,"Flat":2767,
                       "Stock":1320,"Coke":21}.items():
        assert sum(int(x[4] or 0) for x in cars if x[1]==name)==total
    routes = data["firs"][1:]
    assert len({r[0] for r in routes})==len(routes)==96
    profiles = {r[0]:set(r[4].split()) for r in data["profiles"][1:]}
    assert {r[6] for r in cars} | {"pass","mail"} == profiles.keys()
    core = {r[6] for r in cars if r[7]=="1"} | {"pass","mail"}
    assert all(len(r[0])==4 and core.intersection(r[3].split()) for r in routes)
    for k,labels in profiles.items():
        assert labels == {r[0] for r in routes if k in r[3].split()}
    for name,n in economies.items():
        assert sum(name in r[2].split(" / ") for r in routes)==n
    out = (root/"catalog.html").read_text(encoding="utf-8")
    for key,obj in {"ROWS":data, "REFS":sources, "ECON":list(economies)}.items():
        out = out.replace("@@"+key+"@@",json.dumps(obj,ensure_ascii=False).replace("<",r"\u003c"))
    dest.write_text(out,encoding="utf-8")
    print("1954 totals, source keys, cargo labels and five economy mappings passed.")
    print(", ".join(f"{len(rows)-1} {key}" for key,rows in data.items()))

if __name__=="__main__":
    build()
