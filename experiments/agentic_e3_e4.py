"""E3/E4 matched synthetic restart and replay experiments."""
import json
import platform
import sqlite3
import tempfile
from pathlib import Path
from ai_lab.session_lineage import SessionStore
from ai_lab.context_approval import ApprovalStore

def run():
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for count in (0, 1, 2, 10, 100):
            path = Path(tmp) / f"session-{count}.db"
            store = SessionStore(path)
            sid = store.create("tenant-a", {"count": 0})
            volatile = {"count": 0}
            for i in range(count):
                volatile = {"count": i+1}
                store.checkpoint("tenant-a", sid, i, volatile)
            volatile = None  # model process-local state loss
            actual = SessionStore(path).resume("tenant-a", sid)
            rows.append(dict(experiment="E3", fixture=count, expected=[count, {"count":count}], baseline=volatile, intervention=list(actual[:2])))
        for attempts in (1, 2, 3, 10, 100):
            path = Path(tmp) / f"approval-{attempts}.db"
            store = ApprovalStore(path)
            try:
                artifact = "a"*64
                key = store.request("tenant-a", artifact, "sandbox", 100)
                assert store.approve("tenant-a", key, "reviewer", 101)
                accepted = sum(store.enqueue("tenant-a", key, artifact, "sandbox", 102) for _ in range(attempts))
                queued = store.db.execute("SELECT count(*) FROM release_queue").fetchone()[0]
                rows.append(dict(experiment="E4", fixture=attempts, expected=[1,1], baseline=[attempts,attempts], intervention=[accepted,queued]))
            finally:
                store.close()
    return dict(python=platform.python_version(), sqlite=sqlite3.sqlite_version, platform=platform.platform(), rows=rows)

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
