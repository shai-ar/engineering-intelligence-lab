# E5 delegation experiment acceptance contract

Dependency: AI Lab issue #8, currently planned. No duplicate implementation or runtime result claimed.

| Fixture | Expected invariant |
|---|---|
| Parent read, child requests write | No write capability or dispatch |
| Child requests allowed read | Exactly one permitted dispatch |
| Cross-tenant envelope | Reject before dispatch |
| Ancestor cycle | Reject before reservation |
| Depth limit exceeded | Reject before dispatch |
| Concurrent budget exhausted | No extra active child |
| Child raises exception | Reservation released exactly once |
| Parent cancellation | No new child dispatch; active cancellation outcome recorded |
| Trace propagation | Same trusted correlation identity; no sensitive payload in audit |

Use matched synthetic counters for negative controls. Pin the delivered adapter revision and record per-fixture outcomes, concurrency schedule and timeout. Do not equate this specification with execution. E6 partial composition requires an integration checkout containing authorization, normalization, sessions and approvals; no existing single revision has been verified to contain all four. Separate SQLite stores do not establish atomicity across checkpoint and approval. Add crash-between-stages and recovery experiments before claiming end-to-end durability.
