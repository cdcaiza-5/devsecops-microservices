declare function require(name: string): any;
declare const process: any;
function checkCase(id, fn, calls, result, log, exc, mode) {
  const assert = require("node:assert/strict");
  const seen = [], logs = [];
  const mock = new Proxy({}, {get: (_, method) => (...args) => {
    seen.push([method, args]);
    if (mode === "throw") throw new Error("fixture-error");
    return mode === "null" ? null : mode === "alternate" ? "fixture-alternate" : "fixture-ok";
  }});
  const original = console.log;
  let actual = null, raised = false;
  try { console.log = (...args) => { logs.push(args.join(" ")); }; actual = fn(mock); }
  catch (e) { raised = true; }
  finally { console.log = original; }
  try {
    assert.equal(raised, exc); assert.deepEqual(seen, calls);
    assert.deepEqual(logs, log === null ? [] : [log]);
    if (result === "@range") assert.ok(Number.isInteger(actual) && actual >= 100000 && actual <= 999999);
    else assert.deepEqual(actual === undefined ? null : actual, result);
    console.log("PASS " + id);
  } catch (e) { console.log("FAIL " + id + " " + e.message); process.exitCode = 1; }
}
