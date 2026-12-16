"""Crash between durable checkpoint and approval enqueue: explicit recovery."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from ai_lab.session_lineage import SessionStore
from ai_lab.context_approval import ApprovalStore

def run():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        sessions = SessionStore(root / "session.db")
        sid = sessions.create("tenant-a", {"stage": "initial"})
        approvals = ApprovalStore(root / "approval.db")
        artifact = "a" * 64
        try:
            key = approvals.request("tenant-a", artifact, "sandbox", 100)
            assert approvals.approve("tenant-a", key, "reviewer", 101)
            code = """
import os, sys
from ai_lab.session_lineage import SessionStore
SessionStore(sys.argv[1]).checkpoint('tenant-a', sys.argv[2], 0, {'stage':'ready'})
os._exit(73)
"""
            child = subprocess.run([sys.executable, "-c", code, str(root / "session.db"), sid], timeout=15)
            assert child.returncode == 73
            recovered = SessionStore(root / "session.db").resume("tenant-a", sid)
            before = approvals.db.execute("SELECT count(*) FROM release_queue").fetchone()[0]
            assert recovered[:2] == (1, {"stage": "ready"})
            assert before == 0
            approvals.close()
            approvals = ApprovalStore(root / "approval.db")
            first = approvals.enqueue("tenant-a", key, artifact, "sandbox", 102)
            replay = approvals.enqueue("tenant-a", key, artifact, "sandbox", 102)
            after = approvals.db.execute("SELECT count(*) FROM release_queue").fetchone()[0]
            assert (first, replay, after) == (True, False, 1)
            return dict(exit_code=child.returncode, checkpoint_version=recovered[0],
                        queue_before_recovery=before, recovery_accepted=first,
                        replay_accepted=replay, queue_after_recovery=after)
        finally:
            approvals.close()

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
