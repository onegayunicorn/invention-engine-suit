import json
CLASSIFICATIONS=["VERIFIED","ESTABLISHED","CALCULATED","ESTIMATED","HYPOTHETICAL","SPECULATIVE","UNKNOWN"]
def explore(brief,purpose=""):
 text=(brief+" "+purpose).strip()
 if not text:raise ValueError("Enter an invention brief before exploring concepts.")
 s=text.lower(); terms=[(("water","fluid","liquid"),"fluid handling"),(("heat","thermal","cool"),"thermal management"),(("robot","motion","move","mechanical"),"mechanical actuation"),(("sensor","detect","monitor"),"sensing and feedback"),(("energy","power","battery"),"energy management"),(("repair","tool","fix"),"serviceable tooling"),(("air","vent","filter"),"airflow and filtration"),(("software","digital","ai","data"),"digital control")]
 domains=[label for words,label in terms if any(w in s for w in words)]
 focus=domains[0] if domains else "modular functional architecture"
 return [
 {"name":"Modular "+focus.title()+" Architecture","mechanism":f"Separate the core function into replaceable modules. A primary module performs {focus}; interface modules provide input, output and service access. Exact mechanism and interfaces require detailed design.","advantages":"Supports incremental prototyping, fault isolation and component replacement.","risks":"Interfaces add complexity, size, cost and potential failure points. Module boundaries need validation.","confidence":"HYPOTHETICAL"},
 {"name":"Passive-First Adaptive Configuration","mechanism":"Use geometry, compliant elements or mechanical feedback to achieve the basic function with minimal active control. Add powered actuation only where passive behaviour is insufficient.","advantages":"May reduce energy demand and control complexity; can support graceful failure if properly designed.","risks":"Passive behaviour may be sensitive to load, environment, wear and manufacturing variation.","confidence":"HYPOTHETICAL"},
 {"name":"Instrumented Closed-Loop System","mechanism":f"Combine a functional mechanism with sensors, a controller and a defined feedback path. Use measurements to adjust operation around the target function ({focus}).","advantages":"Makes operating state observable and enables measurable test criteria.","risks":"Sensor accuracy, calibration, software faults, power needs and control stability require evaluation.","confidence":"HYPOTHETICAL"}]
def markdown(p):
 out=[f"# {p['name']}",f"**Project ID:** `{p['id']}`","","## Brief",p.get("brief",""),"","## Purpose",p.get("purpose",""),"","## Concepts"]
 for c in p["concepts"]:out += [f"### {c['name']}",c["mechanism"],f"**Status:** {c['confidence']}",f"**Advantages:** {c['advantages']}",f"**Risks:** {c['risks']}",""]
 out += ["## Components","| Code | Name | Role | Interface | Material | Dimensions | Status |","|---|---|---|---|---|---|---|"]
 for c in p["components"]:out.append("| "+" | ".join(str(c.get(k,"")).replace("|","/") for k in ("code","name","role","interface","material","dimensions","status"))+" |")
 out += ["","## Evidence ledger","| Claim | Classification | Basis | Source |","|---|---|---|---|"]
 for c in p["claims"]:out.append("| "+" | ".join(str(c.get(k,"")).replace("|","/") for k in ("statement","classification","basis","source"))+" |")
 out += ["","## Visual Design DNA","```json",json.dumps(p["design_dna"],indent=2,ensure_ascii=False),"```","","## Integrity note","This record does not certify feasibility, patentability, safety, performance, or regulatory compliance."]
 return "\n".join(out)+"\n"
def command_help():
 return "/invent · create project\n/explore · generate proposal directions\n/analyze · summarize evidence classifications\n/blueprint · drawing specification checklist\n/explode · exploded-view checklist\n/prototype · prototype planning\n/validate · validation planning\n/compare · compare concepts\n/refine · revision checkpoint guidance\n/export · use export controls\n/help · show commands"
