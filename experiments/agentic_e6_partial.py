"""E6 partial composition: authorization, normalization, checkpoint, approval.
Requires a checkout containing all four modules. No delegation claim."""
import json
import tempfile
from pathlib import Path
from ai_lab.precall_authorization import Grant, ToolDenied, invoke
from ai_lab.output_normalization import InvalidOutput, normalize_output
from ai_lab.session_lineage import SessionStore
from ai_lab.context_approval import ApprovalStore

def run():
    rows = []
    for case in ("happy", "unauthorized", "malformed", "unapproved", "replay"):
        with tempfile.TemporaryDirectory() as tmp:
            sessions = SessionStore(Path(tmp)/"session.db")
            approvals = ApprovalStore(Path(tmp)/"approval.db")
            try:
                sid = sessions.create("tenant-a", {"stage":"initial"})
                artifact = "a"*64
                key = approvals.request("tenant-a", artifact, "sandbox", 100)
                if case != "unapproved":
                    assert approvals.approve("tenant-a", key, "reviewer", 101)
                calls = []
                def lookup():
                    calls.append(1)
                    return "{" if case == "malformed" else '{"status":"ok","count":1}'
                try:
                    raw = invoke(Grant("tenant-a","reader",frozenset({"read"})),
                                 "tenant-b" if case == "unauthorized" else "tenant-a",
                                 "reader","read",{"read":lookup},{})
                    state = normalize_output(raw)
                    sessions.checkpoint("tenant-a",sid,0,state)
                    approvals.enqueue("tenant-a",key,artifact,"sandbox",102)
                    if case == "replay":
                        approvals.enqueue("tenant-a",key,artifact,"sandbox",102)
                except (ToolDenied, InvalidOutput):
                    pass
                actual = [len(calls), sessions.resume("tenant-a",sid)[0],
                          approvals.db.execute("SELECT count(*) FROM release_queue").fetchone()[0]]
                expected = {"happy":[1,1,1],"unauthorized":[0,0,0],"malformed":[1,0,0],
                            "unapproved":[1,1,0],"replay":[1,1,1]}[case]
                rows.append(dict(case=case,expected=expected,actual=actual,passed=actual==expected))
            finally:
                approvals.close()
    return rows

if __name__ == "__main__":
    rows = run()
    print(json.dumps(rows,indent=2))
    raise SystemExit(0 if all(r["passed"] for r in rows) else 1)
