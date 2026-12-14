"""Additional E3/E4 failure invariants; synthetic SQLite stores only."""
import json
import sqlite3
import tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from ai_lab.session_lineage import SessionStore, SessionConflict, SessionBusy
from ai_lab.context_approval import ApprovalStore

def rejected(fn, error):
    try:
        fn()
    except error:
        return True
    return False

def run():
    rows = {}
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"sessions.db"
        s = SessionStore(path, timeout=0)
        sid = s.create("a", {"n":0})
        child = s.fork("a", sid, 0)
        s.checkpoint("a",sid,0,{"n":1})
        rows["fork_isolation"] = s.resume("a",child) == (0,{"n":0},sid,0)
        rows["stale_write"] = rejected(lambda:s.checkpoint("a",sid,0,{"n":2}),SessionConflict)
        rows["tenant_isolation"] = rejected(lambda:s.resume("b",sid),SessionConflict)
        db = sqlite3.connect(path)
        try:
            db.execute("BEGIN IMMEDIATE")
            rows["contention"] = rejected(lambda:s.checkpoint("a",sid,1,{"n":2}),SessionBusy)
        finally:
            db.close()
        rows["retry_after_contention"] = s.checkpoint("a",sid,1,{"n":2}) == 2
        path = Path(tmp)/"approvals.db"
        a = ApprovalStore(path)
        try:
            digest = "a"*64
            key = a.request("a",digest,"sandbox",100)
            assert a.approve("a",key,"reviewer",101)
            a.db.execute("CREATE TRIGGER reject_queue BEFORE INSERT ON release_queue BEGIN SELECT RAISE(ABORT, 'injected'); END")
            rows["rollback"] = rejected(lambda:a.enqueue("a",key,digest,"sandbox",102),sqlite3.IntegrityError)
            a.db.execute("DROP TRIGGER reject_queue")
            a.db.commit()
            barrier = Barrier(2)
            def attempt():
                store = ApprovalStore(path)
                try:
                    barrier.wait(timeout=5)
                    return store.enqueue("a",key,digest,"sandbox",102)
                finally:
                    store.close()
            with ThreadPoolExecutor(max_workers=2) as pool:
                outcomes = list(pool.map(lambda _:attempt(),range(2)))
            rows["concurrent_retry"] = sorted(outcomes)==[False,True]
            rows["single_queue_record"] = a.db.execute("SELECT count(*) FROM release_queue").fetchone()[0]==1
        finally:
            a.close()
    return rows

if __name__ == "__main__":
    rows = run()
    print(json.dumps(rows,indent=2,sort_keys=True))
    raise SystemExit(0 if all(rows.values()) else 1)
