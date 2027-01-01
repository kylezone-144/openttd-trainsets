"""Roster reader. Game IDs are permanent, independent of display order."""
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent

@dataclass(frozen=True)
class Stock:
    id: int
    parent: int
    code: str
    title: str
    year: int
    hp: int
    cap: int
    weight: int
    mph: int
    length: int
    body: str
    tags: frozenset
    refs: str
    section: str

    @property
    def keystone(self):
        return "keystone" in self.tags

    @property
    def name(self):
        if self.keystone:return f"Keystone {self.code} {self.title} (fictional)"
        return f"PRR {self.code} - {self.title}"

    @property
    def cargo(self):
        return ("MAIL" if "mail" in self.tags else "PASS") if self.cap else ""

    @property
    def motorcar(self):
        return self.section=="Electric cars and trailers" and self.hp > 0

    @property
    def paint(self):
        if self.id<40:return "tuscan" if "red" in self.tags else "enamel"
        if self.keystone:return "brunswick"
        return 'brunswick' if (self.id<40 and 'red' not in self.tags) or self.body=='tube' and 'stainless' not in self.tags else 'tuscan'

    @property
    def poles(self):
        if not self.hp or 'dc' in self.tags: return []
        if self.motorcar or 'single' in self.tags: return [self.length*2 if self.length==3 else self.length*4-6]
        return [5,4*self.length-6]

def read_fleet():
    seen=set()
    for line in (ROOT/"fleet.txt").read_text(encoding='utf-8').splitlines():
        if line.startswith('#'):
            section=line[2:]
            continue
        if not line: continue
        i,p,c,t,y,h,a,m,s,n,b,d,r=line.split('|')
        v=Stock(int(i),int(p),c,t,*map(int,(y,h,a,m,s,n)),b,frozenset(d.split()),r,section)
        assert v.id not in seen and 3<=v.length<=8 and len(v.name)<64
        seen.add(v.id)
        assert v.parent in seen
        yield v

FLEET=list(read_fleet())
BY_ID={v.id:v for v in FLEET}
NUMBERS={int(k):val for k,val in (s.split("|") for s in (ROOT/"numbers.txt").read_text(encoding="utf8").splitlines())}

def register():
    for s in (ROOT/"register.txt").read_text(encoding="utf8").splitlines():
        part,designation,count=s.split("|")
        base=designation.upper().removesuffix("-TC").replace("-","")
        ids=[v.id for v in FLEET if v.code.upper()==base or
             (base.startswith("P70") and v.code.upper()==base+"R")]
        assert ids,(base,designation)
        yield part,designation,int(count),base,ids

MATCH=list(register())
assert len({b for p,d,n,b,ids in MATCH if p!="Parlor" and not d.startswith("Plan")})==64
