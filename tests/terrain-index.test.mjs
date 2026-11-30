import test from "node:test";
import assert from "node:assert/strict";
import {terrainCandidates} from "../src/terrain-index.mjs";
import {readFileSync} from "node:fs";
const cat=JSON.parse(readFileSync(new URL("../catalog/national-sources.json",import.meta.url)));
test("national catalogue includes mainland and both autonomous regions",()=>{
 for(const r of ["PT-CONT","PT-20","PT-30"]) for(const k of ["terrain","hydrography","land-cover"]) assert.ok(cat.sources.some(s=>s.region===r&&s.kind===k));
 assert.equal(new Set(cat.sources.map(s=>s.id)).size,cat.sources.length);
});
const tile=(path,region,bboxWgs84,res)=>({path,region,bboxWgs84,resolutionM:[res,res]});
const m={schemaVersion:1,tiles:[tile("base","PT-CONT",[-10,37,-6,43],2),tile("detail","PT-CONT",[-9,39,-8,40],.5),tile("az","PT-20",[-32,36,-24,40],30),tile("ma","PT-30",[-18,32,-15,34],30)]};
test("selects highest resolution first",()=>assert.deepEqual(terrainCandidates(m,-8.5,39.5).map(t=>t.path),["detail","base"]));
test("returns regional tiles for island coordinates",()=>{assert.equal(terrainCandidates(m,-25,38)[0].path,"az");assert.equal(terrainCandidates(m,-17,33)[0].path,"ma");});
test("no invented fallback, filters coarse tiles",()=>{assert.deepEqual(terrainCandidates(m,-25,38,{maxResolutionM:2}),[]);assert.deepEqual(terrainCandidates(m,0,0),[]);});
test("rejects invalid coordinates",()=>assert.throws(()=>terrainCandidates(m,NaN,40)));
