// Validate the search script offline against the complete generated roster.
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const html=fs.readFileSync(path.join(__dirname,"../dist/field_guide.html"),"utf8");
const entries=Array.from(html.matchAll(/<details data-year="(\d+)" data-section="([^"]+)" data-keys="([^"]+)" id="v(\d+)"/g),
     ([,year,section,keys,id])=>({dataset:{year,section,keys},id:Number(id)}));
const ui={filters:{addEventListener(){}},count:{},empty:{},year:{value:"9999"},section:{value:""},query:{value:""}};
const documentStub={querySelectorAll(){return entries},getElementById(id){return ui[id]}};
const refresh=Function("document",html.match(/<script>([\s\S]*?)<\/script>/)[1]+"\nreturn filter;")(documentStub);
function ids(q="",section="",year=9999) {
  ui.query.value=q;ui.section.value=section;ui.year.value=String(year);
  refresh();
  return entries.filter(e=>!e.hidden).map(e=>e.id);
}
assert.equal(ids().length,192);
assert.deepEqual(ids("Keystone"),[131,132,220,221,222,223]);
assert.deepEqual(ids("Keystone Limited"),[220,221,222,223]);
assert.deepEqual(ids("Meridian dome"),[222]);
assert.deepEqual(ids("GG-1"),[25,26,27,28]);
assert.deepEqual(ids("GG1","Locomotives",1954),[25,26,27]);
assert.equal(ids("","Locomotives").length,36);
assert.equal(ids("","Electric cars and trailers").length,32);
assert.deepEqual(ids("MP-54E3"),[45]);
assert.deepEqual(ids("P85L snack"),[137]);
assert.deepEqual(ids("zzz"),[]);
assert.equal(ui.empty.hidden,false);
const anchors=new Set(Array.from(html.matchAll(/\bid="(.*?)"/g),m=>m[1]));
for(const [,a] of html.matchAll(/href="#(.*?)"/g))assert(anchors.has(a),"Missing anchor "+a);
console.log("Guide checks passed for class, year, section, combined search and all local links.");
