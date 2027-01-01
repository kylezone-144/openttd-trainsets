// Exercise the generated offline catalog without an external browser dependency.
const assert = require("node:assert/strict");
const path = require("node:path");
const fs = require("node:fs");
const html = fs.readFileSync(path.join(__dirname,"../dist/expansion.html"),"utf8");
const ui = {};
const document = {
  getElementById(id) {return ui[id]??={value:"",add(){},addEventListener(){}};},
  addEventListener(){}
};
const query = Function("document","Option",html.match(/<script>([\s\S]*?)<\/script>/)[1]+
  "\nreturn (v,q='',e='',p='',t='')=>{view=v;input.value=q;econ.value=e;prof.value=p;tier.value=t;show();return $('results').innerHTML}")(
    document,function Option(){});
const count = (...args)=>query(...args).split("<article>").length-1;
assert.equal(count("steam"),146);
assert.equal(count("diesel"),73);
assert.equal(count("diesel","","","","Exclude"),2);
assert.equal(count("steam","","","","Check"),56);
assert.equal(count("freight"),193);
assert.equal(count("firs"),96);
assert.equal(count("firs","","Steeltown"),62);
assert.equal(count("firs","","Temperate Basic"),18);
assert.equal(count("firs","COAL"),1);
assert.equal(count("profiles","","","ore"),1);
assert.match(query("freight","iron ore","Steeltown"),/G39/);
assert.match(query("freight","steel sheet","Steeltown","cover"),/G27 covered/);
assert.match(query("steam","K4s"),/4-6-2/);
assert.match(query("diesel","RF-16"),/Sharknose/);
assert.equal(count("freight","missing-example"),0);
for(const section of ["firs","freight","steam","diesel","profiles"]){
  assert.doesNotMatch(query(section),/undefined|@@ROWS@@/);
}
console.log("Expansion catalog search, refit, priority and economy checks passed.");
