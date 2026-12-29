import assert from "node:assert/strict";
import { readDivisions, divisionWorkspace, divisionThread, watchDivisions } from "./roles.ts";
import { readFileSync } from "node:fs";
const example = readDivisions(readFileSync(new URL("./divisions.example.json", import.meta.url), "utf8"));
const studio = { environmentId: "demo", id: "studio" };
assert.equal(divisionWorkspace(example, [studio]), "director");
assert.equal(divisionWorkspace(example, [studio, studio]), undefined);
assert.equal(divisionWorkspace(example, [{...studio,id:"board"}]), "ceo");
assert.equal(divisionThread(example,"demo","studio","reviews"), "director");
assert.equal(divisionThread(example,"other","studio","reviews"), undefined);
assert.equal(divisionThread(example,"demo","other","reviews"), undefined);
const rows = Array.from({length: 200}, (_,i) => ["pm","demo","studio",String(i)]);
for (const invalid of ["{", "null", "[{}]", JSON.stringify([...rows,rows[0]]), JSON.stringify([...rows,["lead","demo","studio","0"]])])
  assert.throws(() => readDivisions(invalid));
let value = JSON.stringify(rows);
let index;
const file = { async getFile() {
  const bytes = new TextEncoder().encode(value);
  return { size:bytes.length, async arrayBuffer(){return bytes.buffer;} };
}};
const stop = watchDivisions(file,true,next => {index=next;});
try {
  await new Promise(resolve=>setTimeout(resolve,100));
  assert.equal(index.threads.size,200);
  for (const [next,id,expected] of [
    [JSON.stringify([...rows,["pm","demo","studio","new"]]),"new","pm"],
    [JSON.stringify([["pm","demo","studio","other"]]),"new",undefined],
    ["[]","other",undefined],
    ["{","other",undefined],
    [JSON.stringify([rows[0],rows[0]]),"0",undefined],
  ]) {
    value=next;
    await new Promise(resolve=>setTimeout(resolve,12300));
    assert.equal(divisionThread(index,"demo","studio",id),expected);
    if(next.includes('"other"')) assert.equal(divisionThread(index,"demo","studio","other"),"pm");
    if(next==="{" || next.includes('],["pm","demo","studio","0"]')) assert.equal(index,null);
  }
} finally { stop(); }
console.log("Role logic and simulated file updates passed");
