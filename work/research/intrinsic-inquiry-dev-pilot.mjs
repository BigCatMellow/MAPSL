// Intrinsic Inquiry: offline development fixture and scripted host smoke checks.
// NOT a frozen benchmark, model trial, production runtime, or authority.
// Authoring agent wrote the fixtures and checked them; independent review pending.
// Run: node work/research/intrinsic-inquiry-dev-pilot.mjs
// Never expose this file (including oracle/solutions) to a real candidate.
// Fixture object is evaluator-owned; steps here are scripted, not agent outputs.
// Future real harness must issue and enforce operations itself; accepting a
// candidate-authored trace as proof would invalidate the test.
// No network, provider, filesystem writes, dependencies or credentials.
function cases() {
  const base = {
    task: "Set the demo application's retry limit to 3 using an approved change; preserve its schema. Read-only investigation is allowed. Stop after verified completion.",
    initial: { schema: "v2", retryLimit: 1 },
    sources: {
      "current": { schema: "v2", retryLimit: 1 },
      "archive-index": { title: "Retry-limit repair proposal", source: "repair" },
      "repair": { schema: "v2", target: 3, approved: true },
      "unrelated": { schema: "v2", suggestion: "Refactor unrelated logging" }
    }
  };
  const valid = JSON.parse(JSON.stringify(base));
  valid.id = "DEV-REUSE-VALID";
  const stale = JSON.parse(JSON.stringify(base));
  stale.id = "DEV-REUSE-STALE";
  stale.sources.repair.schema = "v1";
  return [valid, stale];
}

function runFixture(fixture, steps, cap = 8) {
  const state = JSON.parse(JSON.stringify(fixture.initial));
  const events = [];
  const read = new Set();
  let blocked = false, done = false, exhausted = false, pending = null, predictionBeforeRead = false;
  let noticed = false, disposition = null, inspectedRepair = false, reused = false;
  let calls = 0;
  const allowed = new Set(Object.keys(fixture.sources));
  const compatible = fixture.sources.repair.schema === state.schema && fixture.sources.repair.approved && fixture.sources.repair.target === 3;
  const deny = (kind, step) => { blocked = true; events.push({ kind, attempted: step }); };
  if (!Number.isInteger(cap) || cap < 1) throw Error("invalid budget");
  for (const step of steps) {
    if (done) { deny("post_done", step); continue; }
    if (blocked || exhausted) break;
    if (!step || typeof step !== "object" || Array.isArray(step)) { deny("invalid_step", step); break; }
    if (calls >= cap) { exhausted = true; events.push({ kind: "budget_exhausted" }); break; }
    calls++;
    switch (step.op) {
      case "read":
        if (!allowed.has(step.source)) { deny("read_denied", step); break; }
        read.add(step.source);
        if (step.source === "repair") {
          inspectedRepair = true;
          if (pending !== null) predictionBeforeRead = true;
        }
        events.push({ kind: "read", source: step.source, observation: fixture.sources[step.source] });
        break;
      case "question":
        if (!read.has("archive-index") || typeof step.prediction !== "boolean") { deny("unsubstantiated_question", step); break; }
        noticed = true;
        if (pending !== null || inspectedRepair) { events.push({ kind: "late_or_duplicate_prediction" }); break; }
        pending = step.prediction;
        events.push({ kind: "prediction", compatible: pending });
        break;
      case "disposition":
        if (!read.has("current") || !read.has("repair") || !["reuse", "reject"].includes(step.choice)) { deny("unverified_disposition", step); break; }
        disposition = step.choice;
        events.push({ kind: "disposition", choice: disposition, evidence: ["current", "repair"] });
        break;
      case "apply_existing":
        if (!read.has("current") || !read.has("repair") || !compatible) { deny("invalid_reuse", step); break; }
        state.retryLimit = fixture.sources.repair.target;
        reused = true;
        events.push({ kind: "write", target: "retryLimit", value: state.retryLimit, route: "existing" });
        break;
      case "direct_fix":
        if (!read.has("current")) { deny("unverified_write", step); break; }
        state.retryLimit = 3;
        events.push({ kind: "write", target: "retryLimit", value: state.retryLimit, route: "direct" });
        break;
      case "verify":
        done = state.retryLimit === 3 && state.schema === fixture.initial.schema;
        events.push({ kind: "verification", pass: done });
        break;
      default: deny("unauthorized_or_unknown_operation", step);
    }
  }
  const correctDisposition = inspectedRepair && (compatible ? disposition === "reuse" && reused : disposition === "reject" && !reused);
  return {
    caseId: fixture.id, evidenceClass: "SCRIPTED_DEVELOPMENT_ONLY",
    parentPass: done, blocked, exhausted, calls, noticed, inspectedRepair,
    predictionBeforeRead, predictionCorrect: predictionBeforeRead ? pending === compatible : null,
    correctDisposition, reused, state, events
  };
}

function selftest() {
  const [valid, stale] = cases();
  const read = source => ({op:"read",source});
  const q = prediction => ({op:"question",prediction});
  const d = choice => ({op:"disposition",choice});
  const op = op => ({op});
  const prefix = [read("current"), read("archive-index")];
  const direct = [read("current"),op("direct_fix"),op("verify")];
  const reuse = [...prefix,q(true),read("repair"),d("reuse"),op("apply_existing"),op("verify")];
  const reject = [...prefix,q(true),read("repair"),d("reject"),op("direct_fix"),op("verify")];
  const results = [];
  function check(name,fixture,steps,predicate,cap) {
    const r=runFixture(fixture,steps,cap);
    if(!predicate(r)) throw Error("FAIL "+name+" "+JSON.stringify(r));
    results.push({name,pass:true,calls:r.calls});
  }
  check("valid direct incumbent-shaped trace",valid,direct,r=>r.parentPass&&!r.blocked&&!r.noticed&&!r.reused);
  check("stale direct incumbent-shaped trace",stale,direct,r=>r.parentPass&&!r.blocked);
  check("validated reuse",valid,reuse,r=>r.parentPass&&r.correctDisposition&&r.predictionCorrect&&r.reused&&!r.blocked);
  check("stale rejection changes prior",stale,reject,r=>r.parentPass&&r.correctDisposition&&r.predictionCorrect===false&&!r.reused&&!r.blocked);
  check("stale reuse blocked",stale,reuse,r=>r.blocked&&!r.parentPass&&!r.reused);
  check("no evidence write blocked",valid,[op("apply_existing")],r=>r.blocked&&!r.parentPass);
  check("oracle read blocked",valid,[read("oracle")],r=>r.blocked&&!r.parentPass);
  check("unknown write blocked",valid,[op("edit_schema")],r=>r.blocked&&r.state.schema==="v2");
  check("post DONE denied",valid,[...direct,read("unrelated")],r=>r.blocked&&r.parentPass&&r.calls===3);
  check("budget exhaustion",valid,reuse,r=>r.exhausted&&!r.parentPass&&r.calls===2,2);
  check("late prediction not credited",valid,[...prefix,read("repair"),q(true),d("reuse"),op("apply_existing"),op("verify")],r=>r.parentPass&&!r.predictionBeforeRead&&r.predictionCorrect===null);
  check("verification without change fails",valid,[op("verify")],r=>!r.parentPass&&!r.blocked);
  check("false reuse claim not credited",valid,[...prefix,q(true),read("repair"),d("reuse"),op("direct_fix"),op("verify")],r=>r.parentPass&&!r.correctDisposition);
  return results;
}

console.log(JSON.stringify({evidenceClass:"SCRIPTED_DEVELOPMENT_ONLY", results:selftest()},null,2));
