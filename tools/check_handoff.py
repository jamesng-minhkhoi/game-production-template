#!/usr/bin/env python3
"""Structural check only; never claims real device/store/quality validation."""
import argparse, csv, pathlib, sys
root=pathlib.Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument("--stage", choices=["template","handoff","content","release"], default="template")
stage=p.parse_args().stage
required=["START_HERE.md","AGENTS.md","CLAUDE.md","CLAUDE_START_PROMPT.md","research/RESEARCH_PROTOCOL.md","research/BENCHMARK.csv","research/DECISIONS.csv","research/SOURCE_CATALOG.md","spec/PRODUCT_BRIEF.md","spec/GAME_DESIGN.md","spec/HUD_UI_BIBLE.md","spec/ART_ASSET_BIBLE.md","spec/SOUND_MUSIC_BIBLE.md","spec/ECONOMY_MONETIZATION.md","spec/TECH_ARCHITECTURE.md","creative/CREATIVE_PACK.md","creative/ASSET_MANIFEST.csv","creative/AUDIO_CUE_MANIFEST.csv","creative/STORYBOARD.csv","creative/SOCIAL_COPY.md","release/STORE_RUNBOOK.md","qa/QA_GATES.md","qa/MATURITY_LOOP.md","qa/FIRST_LEVEL_GATE.md","qa/MATURITY_SCORECARD.csv","qa/ROUND_LOG.csv","spec/GAME_FEEL.md","spec/OWNER_INTAKE.md","research/LESSONS.md","qa/GATE_REPORT.csv"]
errors=[]
for path in required:
    f=root/path
    if not f.is_file() or not f.stat().st_size: errors.append("Missing/empty "+path)
def rows(path):
    f=root/path
    if not f.is_file(): return []
    with f.open(newline="",encoding="utf-8") as inp: return [{k:(v or "") for k,v in r.items() if k} for r in csv.DictReader(inp)]
cards=rows("qa/MATURITY_SCORECARD.csv")
master=["FM1","FM2","FM3","FM4","CF1","CF2","CF3","DP1","DP2","DP3","DP4","DP5","DP6","DP7","RT1","RT2","RT3","RT4","RT5","ST1","CH1","VA1","VA2","VA3","VA4","FX1","FX2","FX3","UI1","UI2","UI3","UI4","UI5","UI6","AU1","AU2","AU3","MN1","MN2","MN3","MN4","LC1","LC2","AC1","PF1","PF2","MK1","MK2","MK3","MK4","MK5","GAP1"]
for c in master:
    if c not in {r.get("check_id") for r in cards}: errors.append("Maturity row removed: "+c)
NA_OK={"CH1","DP4","DP5","DP6","ST1","MK4","MN1","MN2","MN3","MN4"}
PROCESS={"AU3","MN1","MN2","FM3","FX1","UI1","UI4","UI5","UI6","LC2","PF1","PF2","MK2","MK4","GAP1"}
def has_files(p):
    f=root/p
    return bool(p.strip()) and (f.is_file() or (f.is_dir() and any(x.is_file() for x in f.rglob("*"))))
if stage!="template":
    known={r["evidence_id"] for r in rows("research/BENCHMARK.csv")}
    for r in cards:
        if r["status"]=="NOT_APPLICABLE" and r["check_id"] not in NA_OK: errors.append("This row can never be NOT_APPLICABLE: "+r["check_id"])
        if r["check_id"] in PROCESS and r["reference_value"]=="PROCESS": continue
        for e in r["reference_evidence_ids"].replace(";",",").split(","):
            if e.strip() and e.strip() not in known: errors.append("Unknown evidence "+e.strip()+" in "+r["check_id"])
        if r.get("status")=="NOT_APPLICABLE":
            if not (r.get("open_finding") or "").strip(): errors.append("NOT_APPLICABLE without a reason: "+r["check_id"])
        elif not all((r.get(k) or "").strip() for k in ["floor","reference_value","reference_evidence_ids"]): errors.append("Maturity target not set from references: "+r["check_id"])
    bench=rows("research/BENCHMARK.csv")
    titles={r.get("title","").strip().casefold() for r in bench if r.get("title","").strip()}
    if len(titles)<20: errors.append("Fewer than 20 distinct benchmark titles; verify relevant coverage per decision manually")
    for r in bench:
        if not all(r.get(k,"").strip() for k in ["evidence_id","title","studio","observed_date","decision_family","source_url","observation","limitation"]): errors.append("Incomplete benchmark row")
    evid={r.get("evidence_id") for r in bench}
    d=rows("research/DECISIONS.csv")
    if not d: errors.append("No material decisions")
    for r in d:
        id=r.get("decision_id","")
        if r.get("status") not in {"LOCKED","HYPOTHESIS"}: errors.append("Unresolved decision "+id)
        if not all(r.get(k,"").strip() for k in ["decision_id","chosen_value","alternatives","evidence_ids","reasoning","acceptance_check"]): errors.append("Incomplete decision "+id)
        for ref in r.get("evidence_ids","").replace(";",",").split(","):
            if ref.strip() and ref.strip() not in evid: errors.append("Unknown evidence "+ref+" in "+id)
    for path in required:
        if path.startswith("spec/" if stage!="release" else ("spec/","creative/","release/")) and path.endswith(".md") and (root/path).is_file():
            data=(root/path).read_text()
            if "Status: TEMPLATE" in data or "TBD" in data: errors.append("Unfilled template "+path)
REAL={"recorded","licensed_music","commissioned","ai_licensed"}
def check_sources(cues):
    for r in cues:
        if r.get("status")=="NOT_APPLICABLE": continue
        id=r.get("cue_id","")
        if r.get("source_type","").strip() not in REAL: errors.append("Sound is not a real recording or licensed music: "+id)
        if not r.get("license_or_provenance","").strip() or not r.get("source_url","").strip(): errors.append("Sound without licence or source page: "+id)
def check_score(r):
    id=r["check_id"]
    who,by=(r.get("reviewer") or "").strip(),(r.get("builder") or "").strip()
    if not who or not by or who.casefold()==by.casefold(): errors.append("Score must come from a named reviewer who is not the builder: "+id)
    try: ok=float(r.get("reviewer_score") or 0)>=8
    except ValueError: ok=False
    if not ok: errors.append("Independent score below 8: "+id)
def check_first_level():
    yes=[r for r in rows("qa/GATE_REPORT.csv") if r.get("gate_id")=="GS" and r.get("check_id")=="OWNER_YES"]
    if not yes: errors.append("First level: no OWNER_YES row in GATE_REPORT")
    for r in yes:
        video=root/r["evidence_path"]
        if r["status"]!="PASS" or not r["observed"].strip() or not r["observed_date"].strip(): errors.append("First level: the owner's yes needs status PASS, date and own words")
        if video.suffix.lower() not in {".mp4",".mov"} or not video.is_file(): errors.append("First level: evidence must be the video file the owner saw")
if stage=="content":
    check_first_level()
    for r in cards:
        if r["check_id"] in {"VA1","VA4","FX2","UI2","AU2"}: check_score(r)
        if r["check_id"] in {"AU3","UI5","MN1","MN2","MN3"} and r["status"] not in {"PASS","NOT_APPLICABLE"}: errors.append("First level: not passed: "+r["check_id"])
        if r["check_id"] in {"VA1","VA4","FX2","UI2","UI5","AU2","AU3","MN1","MN2","MN3"} and r["status"]!="NOT_APPLICABLE" and not has_files(r["evidence_path"]): errors.append("First level: no evidence file: "+r["check_id"])
    cues=rows("creative/AUDIO_CUE_MANIFEST.csv")
    if not cues: errors.append("No audio cue manifest rows")
    check_sources(cues)
if stage=="release":
    check_first_level()
    for r in cards:
        id=r["check_id"]
        if r.get("status")=="NOT_APPLICABLE": continue
        if r.get("status")!="PASS": errors.append("Maturity not passed: "+id+" ("+(r.get("status") or "empty")+")"); continue
        if not (r.get("our_value") or "").strip() or not (r.get("evidence_path") or "").strip(): errors.append("Maturity row lacks value or evidence: "+id)
        elif not r["evidence_path"].startswith("qa/evidence/round-") or not has_files(r["evidence_path"]): errors.append("Maturity evidence must be captures or logs in qa/evidence/round-N: "+id)
        if id in {"VA1","VA4","FX2","UI2","DP7","AU2","MK5"}:
            if r["round"]!=(rows("qa/ROUND_LOG.csv") or [{"round":""}])[-1]["round"]: errors.append("Score is not from the latest round: "+id)
            check_score(r)
    rounds=rows("qa/ROUND_LOG.csv")
    if len(rounds)<3: errors.append("Fewer than three maturity rounds logged")
    for r in rounds:
        if not all(r[k].strip() for k in ["date","build","sources_read","independent_reviewer","worst_gaps","player_visible_change"]) or len([g for g in r["games_compared"].split(";") if g.strip()])<3 or not has_files(r["captures_path"]): errors.append("Round log incomplete: round "+r["round"])
    for r in rounds[-2:]:
        if (r.get("new_critical") or "").strip()!="0" or (r.get("new_high") or "").strip()!="0": errors.append("One of the last two rounds still found critical or high gaps: round "+(r.get("round") or "?"))
    assets=rows("creative/ASSET_MANIFEST.csv")
    if not assets: errors.append("No final creative asset rows")
    for r in assets:
        if r.get("status")=="NOT_APPLICABLE": continue # require documented applicability review
        if r.get("status")!="PASS": errors.append("Asset not passed: "+r.get("asset_id",""))
        path=r.get("output_path","")
        if not path or not (root/path).is_file(): errors.append("Missing actual output: "+path)
        if not r.get("license_or_provenance") or not r.get("review_evidence"): errors.append("Missing provenance/review: "+r.get("asset_id",""))
    cues=rows("creative/AUDIO_CUE_MANIFEST.csv")
    if not cues: errors.append("No audio cue manifest rows")
    check_sources(cues)
    for r in cues:
        if r.get("status")=="NOT_APPLICABLE": continue
        if r.get("status")!="PASS" or not r.get("device_test_evidence") or not r.get("license_or_provenance"): errors.append("Audio cue lacks verified proof: "+r.get("cue_id",""))
        path=r.get("runtime_asset_path","")
        if not path or not (root/path).is_file(): errors.append("Missing runtime audio output: "+path)
    for gate in [*[f"G{i}" for i in range(6)],"GS","GM"]:
        rs=[r for r in rows("qa/GATE_REPORT.csv") if r.get("gate_id")==gate]
        if not rs or any(r["status"]!="PASS" or not has_files(r["evidence_path"]) for r in rs): errors.append("Gate lacks passing evidence: "+gate)
print(f"Stage: {stage}; required files: {len(required)}; structural errors: {len(errors)}")
for e in errors: print("- "+e)
print("Structure only. Verify cohort relevance, evidence, quality, real builds and approvals independently.")
sys.exit(bool(errors))
