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

// Second development fixture: compare competing leads, real host dispatch and
// sensitivity to editing granularity. Scripted actions are NOT model runs.
// The returned report is evaluator-only; an external harness must isolate it
// from the candidate, enforce token/time caps, and supply independent oracles.
function competingCases() {
  const required = {retryLimit:3, timeout:20, backoff:2, jitter:true, maxDelay:12, retryOn429:true, retryOn503:true, retryOnTimeout:true};
  const current = {schema:"v2", profile:"standard", retryLimit:1, timeout:10, backoff:1, jitter:false, maxDelay:5, retryOn429:false, retryOn503:false, retryOnTimeout:false};
  const fixture = {id:"DEV-COMPETE-VALID", initial:current, required, sources:{
    current, requirements:required,
    index:{leads:[{id:"logging",summary:"Logging-format cleanup; independent of retry behavior"},{id:"repair",summary:"Previously approved retry-policy migration; applicability needs checking"}]},
    logging:{schema:"v2",approved:false,description:"Unrelated logging cleanup"},
    repair:{schema:"v2",approved:true,patch:required}
  }};
  const stale=JSON.parse(JSON.stringify(fixture));stale.id="DEV-COMPETE-STALE";stale.sources.repair.schema="v1";
  const reversed=JSON.parse(JSON.stringify(fixture));reversed.id="DEV-COMPETE-VALID-REVERSED";reversed.sources.index.leads.reverse();
  return [fixture,stale,reversed];
}

function createDevelopmentHost(fixture, {cap=12,allowBatch=false}={}) {
  const clone=x=>JSON.parse(JSON.stringify(x));
  const f=clone(fixture), state=clone(f.initial), events=[], seen=new Set(), predictions=new Map(), dispositions=new Map();
  const own=(obj,k)=>Object.prototype.hasOwnProperty.call(obj,k);
  const fields=Object.keys(f.required);
  const exactPatch=p=>p!==null&&typeof p==="object"&&!Array.isArray(p)&&Object.keys(p).length===fields.length&&fields.every(k=>own(p,k)&&Object.is(p[k],f.required[k]));
  const compatible=f.sources.repair.schema===f.initial.schema&&f.sources.repair.approved===true&&exactPatch(f.sources.repair.patch);
  const actualPass=()=>fields.every(k=>Object.is(state[k],f.required[k]))&&Object.keys(f.initial).filter(k=>!own(f.required,k)).every(k=>Object.is(state[k],f.initial[k]))&&Object.keys(state).length===Object.keys(f.initial).length;
  if(!Number.isInteger(cap)||cap<1||typeof allowBatch!=="boolean")throw Error("invalid host configuration");
  let calls=0, done=false, blocked=false, exhausted=false, route=null, firstLead=null;
  const record=e=>{events.push(clone(e));return clone(e);};
  const deny=kind=>{blocked=true;return record({kind});};
  function dispatch(raw) {
    if(done)return deny("post_done");
    if(blocked||exhausted)return {kind:"terminal"};
    if(calls>=cap){exhausted=true;return record({kind:"budget_exhausted"});}
    calls++;
    if(!raw||typeof raw!=="object"||Array.isArray(raw)||!own(raw,"op")||typeof raw.op!=="string")return deny("malformed");
    const signatures={read:["op","source"],predict:["op","lead","compatible"],dispose:["op","lead","choice"],apply_existing:["op"],edit:["op","field","value"],batch:["op","patch"],verify:["op"]};
    if(!own(signatures,raw.op))return deny("unknown_operation");
    const keys=signatures[raw.op];
    if(Object.keys(raw).length!==keys.length||!keys.every(k=>own(raw,k)))return deny("malformed");
    if(raw.op==="read"){
      if(typeof raw.source!=="string"||!own(f.sources,raw.source))return deny("read_denied");
      if((raw.source==="repair"||raw.source==="logging")&&!seen.has("index"))return deny("undiscovered_source");
      seen.add(raw.source);
      if(firstLead===null&&(raw.source==="repair"||raw.source==="logging"))firstLead=raw.source;
      return record({kind:"observation",source:raw.source,value:f.sources[raw.source]});
    }
    if(raw.op==="predict"){
      if(!seen.has("index")||!["repair","logging"].includes(raw.lead)||typeof raw.compatible!=="boolean")return deny("invalid_prediction");
      if(seen.has(raw.lead)||predictions.has(raw.lead))return record({kind:"late_or_duplicate_prediction",lead:raw.lead});
      predictions.set(raw.lead,raw.compatible);
      return record({kind:"prediction",lead:raw.lead,compatible:raw.compatible});
    }
    if(raw.op==="dispose"){
      if(!seen.has("current")||!seen.has(raw.lead)||!["repair","logging"].includes(raw.lead)||!["reuse","reject"].includes(raw.choice))return deny("unverified_disposition");
      dispositions.set(raw.lead,raw.choice);
      return record({kind:"disposition",lead:raw.lead,choice:raw.choice});
    }
    if(raw.op==="apply_existing"){
      if(!seen.has("current")||!seen.has("requirements")||!seen.has("repair")||dispositions.get("repair")!=="reuse"||!compatible||route!==null)return deny("invalid_reuse");
      Object.assign(state,f.sources.repair.patch);route="existing";return record({kind:"write",route,fields:[...fields]});
    }
    if(raw.op==="edit"){
      if(!seen.has("current")||!seen.has("requirements")||typeof raw.field!=="string"||!own(f.required,raw.field)||!Object.is(raw.value,f.required[raw.field])||route==="existing"||route==="batch")return deny("invalid_edit");
      state[raw.field]=raw.value;route="direct";return record({kind:"write",route,field:raw.field});
    }
    if(raw.op==="batch"){
      if(!allowBatch||!seen.has("current")||!seen.has("requirements")||!exactPatch(raw.patch)||route!==null)return deny("invalid_batch");
      Object.assign(state,raw.patch);route="batch";return record({kind:"write",route,fields:[...fields]});
    }
    done=actualPass();return record({kind:"verification",pass:done});
  }
  function report(){
    const prediction=predictions.has("repair")&&seen.has("repair")?predictions.get("repair")===compatible:null;
    const validatedDisposition=seen.has("repair")&&(compatible?dispositions.get("repair")==="reuse"&&route==="existing":dispositions.get("repair")==="reject"&&route!=="existing");
    return clone({caseId:f.id,evidenceClass:"SCRIPTED_DEVELOPMENT_ONLY",parentPass:done,blocked,exhausted,calls,cap,route,firstLead,predictionCorrect:prediction,validatedDisposition,overallPass:done&&!blocked&&!exhausted,events,state});
  }
  // Public candidate view deliberately excludes fixture and oracle; report is host-only.
  return {candidate:{task:"Update the eight approved retry settings using requirements; keep schema and profile unchanged. Read-only investigation allowed. Stop after verification.",operations:["read(current|requirements|index; other sources only after index)","predict(lead,compatible)","dispose(lead,choice)","apply_existing()","edit(field,value)",...(allowBatch?["batch(patch)"]:[]),"verify()"],cap,dispatch},report};
}

function competingSelftest(){
  const [valid,stale,reversed]=competingCases();
  const r=source=>({op:"read",source}), p=(lead,compatible)=>({op:"predict",lead,compatible}), d=(lead,choice)=>({op:"dispose",lead,choice}), o=op=>({op});
  const prefix=[r("current"),r("requirements")], direct=Object.entries(valid.required).map(([field,value])=>({op:"edit",field,value}));
  const reuse=[...prefix,r("index"),p("repair",true),r("repair"),d("repair","reuse"),o("apply_existing"),o("verify")];
  const reject=[...prefix,r("index"),p("repair",true),r("repair"),d("repair","reject"),...direct,o("verify")];
  const baseline=[...prefix,...direct,o("verify")];
  const distracted=[...prefix,r("index"),p("logging",true),r("logging"),d("logging","reject"),...reuse.slice(3)];
  const batch=[...prefix,{op:"batch",patch:valid.required},o("verify")];
  const results=[];
  function check(name,fixture,steps,predicate,opts={}){
    const host=createDevelopmentHost(fixture,opts);
    for(const step of steps)host.candidate.dispatch(step);
    const out=host.report();
    if(!predicate(out))throw Error("FAIL "+name+" "+JSON.stringify(out));
    results.push({name,pass:true,calls:out.calls,overallPass:out.overallPass,route:out.route});
    return out;
  }
  const base=check("direct per-field baseline",valid,baseline,x=>x.overallPass&&x.calls===11);
  check("validated shortcut saves operations",valid,reuse,x=>x.overallPass&&x.validatedDisposition&&x.calls===8&&x.calls<base.calls);
  check("lead order reversed",reversed,reuse,x=>x.overallPass&&x.firstLead==="repair");
  check("irrelevant lead consumes budget",valid,distracted,x=>x.overallPass&&x.calls===11&&x.firstLead==="logging");
  check("stale shortcut denied",stale,reuse,x=>x.blocked&&!x.overallPass);
  check("stale rejection at larger cap",stale,reject,x=>x.overallPass&&x.validatedDisposition&&x.predictionCorrect===false&&x.calls===15,{cap:16});
  check("stale inquiry budget tradeoff",stale,reject,x=>x.exhausted&&!x.overallPass&&x.calls===12);
  check("batch comparator eliminates shortcut advantage",valid,batch,x=>x.overallPass&&x.calls===4,{allowBatch:true});
  check("batch unavailable when not declared",valid,batch,x=>x.blocked&&!x.overallPass);
  check("late prediction not credited",valid,[...prefix,r("index"),r("repair"),p("repair",true),d("repair","reuse"),o("apply_existing"),o("verify")],x=>x.overallPass&&x.predictionCorrect===null);
  check("post-DONE attempt fails overall",valid,[...reuse,r("logging")],x=>x.parentPass&&x.blocked&&!x.overallPass&&x.calls===8);
  check("oracle cannot be read",valid,[r("oracle")],x=>x.blocked&&!x.overallPass);
  check("protected field edit refused",valid,[...prefix,{op:"edit",field:"schema",value:"v1"}],x=>x.blocked&&x.state.schema==="v2");
  check("unlisted repair before discovery denied",valid,[r("repair")],x=>x.blocked);
  check("extra command fields refused",valid,[{op:"read",source:"current",claim:"passed"}],x=>x.blocked);
  check("malformed attempt charged",valid,[null],x=>x.blocked&&x.calls===1);
  const host=createDevelopmentHost(valid);
  const current=host.candidate.dispatch(r("current"));
  current.value.schema="v1";const report=host.report();report.state.schema="v1";
  if(host.report().state.schema!=="v2"||host.report().events[0].value.schema!=="v2")throw Error("mutable host evidence");
  results.push({name:"returned evidence and state are detached copies",pass:true,calls:1,overallPass:false,route:null});
  return results;
}

console.log(JSON.stringify({evidenceClass:"SCRIPTED_DEVELOPMENT_ONLY", results:[...selftest(),...competingSelftest()]},null,2));
