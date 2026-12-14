"""Recovery must not bypass expiry or artifact binding (synthetic clock)."""
import json
import tempfile
from pathlib import Path
from ai_lab.context_approval import ApprovalStore
from ai_lab.session_lineage import SessionStore

def run():
    rows = []
    for case, tenant, artifact, now, expected in (
        ("valid", "tenant-a", "a"*64, 399, True),
        ("expiry-boundary", "tenant-a", "a"*64, 400, False),
        ("wrong-tenant", "tenant-b", "a"*64, 399, False),
        ("changed-artifact", "tenant-a", "b"*64, 399, False),
    ):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"approval.db"
            sessions = SessionStore(Path(tmp)/"session.db")
            sid = sessions.create("tenant-a", {"stage":"pending"})
            store = ApprovalStore(path)
            try:
                key = store.request("tenant-a", "a"*64, "sandbox", 100)
                assert store.approve("tenant-a", key, "reviewer", 101)
                sessions.checkpoint("tenant-a", sid, 0, {"stage":"checkpointed"})
            finally:
                store.close()
            store = ApprovalStore(path)
            try:
                version = SessionStore(Path(tmp)/"session.db").resume("tenant-a",sid)[0]
                accepted = store.enqueue(tenant,key,artifact,"sandbox",now)
                count = store.db.execute("SELECT count(*) FROM release_queue").fetchone()[0]
                rows.append(dict(case=case, expected=[1,expected,int(expected)],
                                 actual=[version,accepted,count]))
            finally:
                store.close()
    return rows

if __name__ == "__main__":
    rows = run()
    print(json.dumps(rows, indent=2))
    raise SystemExit(0 if all(r["expected"] == r["actual"] for r in rows) else 1)
