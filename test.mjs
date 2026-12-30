import assert from "node:assert/strict";
import { divisionBand, divisionSections, readDivisions, divisionWorkspace, divisionThread, watchDivisions } from "./roles.ts";
import { readFileSync } from "node:fs";
const example = readDivisions(readFileSync(new URL("./divisions.example.json", import.meta.url), "utf8"));
const studio = { environmentId: "demo", id: "studio" };
assert.equal(divisionWorkspace(example, [studio]), "director");
assert.equal(divisionWorkspace(example, [studio, studio]), undefined);
assert.equal(divisionWorkspace(example, [{...studio,id:"board"}]), "ceo");
assert.equal(divisionThread(example,"demo","studio","reviews"), "director");
assert.equal(divisionThread(example,"other","studio","reviews"), undefined);
assert.equal(divisionThread(example,"demo","other","reviews"), undefined);
const folder = (...ids) => ({ group: { memberProjects: ids.map(id => ({ environmentId: "demo", id })) } });
const input = ["tools", "board", "atlas", "studio", "library", "other"].map(id => folder(id));
const summary = sections => sections.map(({ name, count, folders }) =>
  [name, count, folders.map(item => item.group.memberProjects[0].id)]);
assert.deepEqual(summary(divisionSections(example, input, new Set(["Design"]))), [
  ["", 1, ["board"]], ["Design", 3, []], ["Engineering", 1, ["tools"]], ["", 1, ["other"]],
]);
assert.deepEqual(summary(divisionSections(example, [folder("studio", "atlas"), folder("atlas", "tools")], new Set())),
  [["Design", 1, ["studio"]], ["", 1, ["atlas"]]]);
const legacy = readDivisions('[["ceo","demo","board"],["lead","demo","studio","reviews"]]');
assert.deepEqual(divisionSections(legacy, input, new Set())[0].folders, input);
assert.equal(divisionThread(legacy, "demo", "studio", "reviews"), "director");
assert.equal(divisionThread(readDivisions('[["pm","demo","studio","reviews"]]'), "demo", "studio", "reviews"), "pm");
assert.equal(divisionThread(example, "demo", "studio", "normal"), undefined);
for (const bad of [
  [["division","a","p"," "]],
  [["division","a","p","Design","<svg>"]],
  [["division","a","p","A"],["division","a","p","B"]],
  [["division","a","p"]],
  [["division","a","p","A","code","extra"]],
]) assert.throws(() => readDivisions(JSON.stringify(bad)));
const provider = readFileSync(new URL("./provider.tsx", import.meta.url), "utf8");
assert.doesNotMatch(provider, /--sidebar-width|data-mobile|100vw|max-width\s*:/);
for (const [surface, ink] of [[32, 235], [251, 32]]) {
  assert.equal(divisionBand(undefined, true), undefined);
  assert.equal(divisionBand("pm", false).height, undefined);
  for (const role of ["director", "pm"]) {
    const style = divisionBand(role, true);
    assert.equal(style.height, 32);
    assert.equal(style.backgroundSize, "2px 16px, 100% 100%");
    assert.equal(style.backgroundPosition, "left center, center");
    assert.equal(style.backgroundRepeat, "no-repeat");
    assert.equal(style.backgroundColor, undefined);
    const [, r, g, b, alpha] = style.backgroundImage.match(/rgb\((\d+) (\d+) (\d+) \/ (0\.14)\)/).map(Number);
    const linear = x => ((x / 255 + 0.055) / 1.055) ** 2.4;
    const [red, green, blue] = [r, g, b].map(c => linear(surface * (1 - alpha) + c * alpha));
    const bg = 0.2126 * red + 0.7152 * green + 0.0722 * blue;
    const fg = linear(ink);
    assert.ok((Math.max(bg, fg) + 0.05) / (Math.min(bg, fg) + 0.05) >= 4.5);
    assert.equal(style.width, undefined);
    assert.equal(style.maxWidth, undefined);
  }
}
assert.notEqual(divisionBand("pm", true).backgroundImage, divisionBand("director", true).backgroundImage);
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
