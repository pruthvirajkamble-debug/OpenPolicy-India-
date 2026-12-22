// A lightweight DOM mock for testing the lab's calculation and event handlers.
// This does not replace real-browser visual/accessibility testing.
import {readFileSync} from "node:fs";
import {runInNewContext} from "node:vm";
import assert from "node:assert/strict";

class Element {
  constructor(tag) {this.tagName=tag;this.children=[];this.textContent="";this.value="";this.style={};this.attrs={};this.disabled=false;}
  append(...nodes){this.children.push(...nodes);}
  replaceChildren(...nodes){this.children=nodes;}
  setAttribute(k,v){this.attrs[k]=v;}
  addEventListener(k,v){this["on"+k]=v;}
  get firstChild(){return this.children[0];}
  get tBodies(){return this.children.filter(c=>c.tagName==="tbody");}
  get rows(){return this.children;}
  get cells(){return this.children;}
  click(){if(this.onclick&&!this.disabled)this.onclick();}
  remove(){}
}
const ids=["scenario","matrixTable","bars","overview","downloadMatrix","indicatorTable","downloadMonitor","monitorStatus","reset","addOption","addCriterion","equal","addIndicator","evidence","save","load"];
const els=Object.fromEntries(ids.map(id=>[id,new Element("section")]));
els.scenario.value="flood";
const doc={getElementById:id=>els[id],createElement:tag=>new Element(tag),body:new Element("body")};
let blob;
const context={document:doc,Node:Element,Blob,URL:{createObjectURL:b=>{blob=b;return "blob:mock";},revokeObjectURL:()=>{}},setTimeout:fn=>fn()};
const html=readFileSync(new URL("../docs/index.html",import.meta.url),"utf8");
const source=html.match(/<script>([\s\S]*?)<\/script>/)[1];
runInNewContext(source,context);
const findText=e=>e.textContent+" "+e.children.map(findText).join(" ");
assert.match(findText(els.overview),/Community early warning \(3.850\/5\)/);
assert.match(findText(els.indicatorTable),/62.5%/);
els.equal.click();
assert.match(findText(els.overview),/Community early warning \(4.000\/5\)/);
const firstWeight=els.matrixTable.tBodies[0].rows[0].cells[1].firstChild;
firstWeight.value="-5"; firstWeight.oninput();
assert.equal(els.downloadMatrix.disabled,true);
els.reset.click();
els.addOption.click();
assert.equal(els.matrixTable.tBodies[0].rows.length,5);
els.matrixTable.tBodies[0].rows[4].cells.at(-1).firstChild.click();
assert.equal(els.matrixTable.tBodies[0].rows.length,4);
els.addCriterion.click();
assert.equal(els.matrixTable.children[0].rows[0].cells.length,7);
els.matrixTable.children[0].rows[0].cells[5].children[1].click();
assert.equal(els.matrixTable.children[0].rows[0].cells.length,6);
els.downloadMatrix.click();
assert.match(await blob.text(),/Community early warning/);
els.scenario.value="education";
els.scenario.onchange();
assert.match(findText(els.overview),/Integrated support \(4.100\/5\)/);
els.addIndicator.click();
assert.equal(els.indicatorTable.tBodies[0].rows.length,4);
els.indicatorTable.tBodies[0].rows[3].cells.at(-1).firstChild.click();
assert.equal(els.indicatorTable.tBodies[0].rows.length,3);
els.downloadMonitor.click();
assert.match(await blob.text(),/66\.666667/);
console.log("Lab calculations, input validation, add/remove handlers, scenario switch and CSV exports passed.");
