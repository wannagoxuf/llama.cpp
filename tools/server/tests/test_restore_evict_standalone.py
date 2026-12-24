#!/usr/bin/env python3
# Standalone functional test for the tp2-restore-fix (evict-one-at-a-time on restore failure).
# Bypasses pytest/conftest (avoids load_all() network downloads). Uses local Qwen2.5-0.5B.
#
# Restore-failure reproduction config (mirrors production):
#   GLIMMER_IDLE_KEEP=1   -> idle slots keep KV residue (launch path does not clear)
#   GLIMMER_BACKFILL=1    -> dequeue-time admission gate defers tasks that don't fit (no slot-1 clear)
#   GLIMMER_KV_RESERVE>0  -> admission projection counts a reservation, making the pool "full" sooner
# Then a divergent long request is admitted (lone-exit) but its host-cache restore needs more free
# cells than remain -> "failed to find N available cells" -> the fix evicts idle slots one at a time.
#
# Run:  .venv-test/bin/python test_restore_evict_standalone.py
import os, sys, time, tempfile, io, contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from utils import ServerProcess  # noqa: E402

BIN = "/D/home/wannago/work/glimmer-turbo-tp2-restore-fix/build-cpu/bin/llama-server"
MODEL = "/D/home/wannago/work/models/_test-small/qwen2.5-0.5b-instruct-q4_k_m.gguf"

results = []
def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))
    print(("PASS" if cond else "FAIL"), "-", name, ("| " + detail if detail else ""))

def run_case(idle_keep, restore_evict, tag, backfill=1, kv_reserve=64):
    print("\n===== CASE %s (IDLE_KEEP=%s BACKFILL=%s KV_RESERVE=%s RESTORE_EVICT=%s) =====" %
          (tag, idle_keep, backfill, kv_reserve, restore_evict))
    fd, log_path = tempfile.mkstemp(suffix=".log")
    os.close(fd)
    s = ServerProcess()
    s.server_path = BIN
    s.server_port = 18200 + (0 if tag == "fix-on" else 1)
    s.model_file = MODEL
    s.model_hf_repo = None
    s.model_hf_file = None
    s.n_ctx = 256
    s.n_batch = 32
    s.n_slots = 2
    s.n_predict = 1
    s.temperature = 0.0
    s.seed = 42
    s.server_slots = True
    s.kv_unified = True
    s.cache_ram = 100
    s.log_path = log_path
    s.server_env = {
        "GLIMMER_IDLE_KEEP": str(idle_keep),
        "GLIMMER_BACKFILL": str(backfill),
        "GLIMMER_KV_RESERVE": str(kv_reserve),
        "GLIMMER_BACKFILL_MAX_WAIT_MS": "50",
        "GLIMMER_RESTORE_EVICT": str(restore_evict),
    }
    buf = io.StringIO()
    err = None
    try:
        with contextlib.redirect_stdout(buf):
            s.start(timeout_seconds=120)
            res = s.make_request("POST", "/tokenize", data={"content": "Hello world"})
            toks = res.body["tokens"]
            t0, t1 = toks[0], toks[-1]
            # Two disjoint long prompts fill both slots' residue (200 + 200 = 400 > n_ctx 256).
            prompt_a = [t0] * 200
            prompt_b = [t1] * 200
            for p, slot in ((prompt_a, 0), (prompt_b, 1)):
                r = s.make_request("POST", "/completion", data={"prompt": p, "n_predict": 1, "cache_prompt": True, "id_slot": slot})
                assert r.status_code == 200, r.body
            # Divergent long request: low LCP with both residues -> admission gate + restore path.
            prompt_c = [t0] * 120 + [t1] * 80
            r = s.make_request("POST", "/completion", data={"prompt": prompt_c, "n_predict": 1, "cache_prompt": True}, timeout=120)
            assert r.status_code == 200, r.body
            timings = r.body.get("timings", {})
            cache_n = timings.get("cache_n", -1)
            prompt_n = timings.get("prompt_n", -1)
    except Exception as e:
        err = e
        import traceback; traceback.print_exc()
    finally:
        try:
            s.stop()
        except Exception:
            pass
        log = ""
        try:
            with open(log_path) as f:
                log = f.read()
            os.unlink(log_path)
        except Exception:
            log = ""

    out = {
        "err": err, "cache_n": cache_n if "cache_n" in dir() else -1,
        "prompt_n": prompt_n if "prompt_n" in dir() else -1,
        "kv_evict_restore": log.count("[kv-evict-restore]"),
        "old_retry": log.count("retrying prompt restore after clearing idle slots"),
        "failed_to_find": log.count("failed to find"),
        "restore_err": log.count("restore failed after evicting"),
        "cancel_task": log.lower().count("cancel"),
        "archived": log.count("archived"),
        "without_archiving": log.count("without archiving"),
        "log": log,
    }
    print("  err=%s cache_n=%s prompt_n=%s | kv-evict-restore=%d old_retry=%d failed_to_find=%d restore_err=%d" %
          (err, out["cache_n"], out["prompt_n"], out["kv_evict_restore"], out["old_retry"], out["failed_to_find"], out["restore_err"]))
    return out

def main():
    if not os.path.exists(BIN):
        print("MISSING BIN", BIN); sys.exit(2)
    if not os.path.exists(MODEL):
        print("MISSING MODEL", MODEL); sys.exit(2)

    c1 = run_case(1, 1, "fix-on")
    c2 = run_case(1, 0, "fix-off-env")

    print("\n===== ASSERTIONS =====")
    check("fix-on: request completed (no exception)", c1["err"] is None, "err=%s" % c1["err"])
    check("fix-off-env: request completed (no exception)", c2["err"] is None, "err=%s" % c2["err"])
    # The restore-failure path was exercised at least in one case (failed_to_find seen).
    check("restore-failure path exercised (failed_to_find seen)",
          c1["failed_to_find"] > 0 or c2["failed_to_find"] > 0,
          "fix-on=%d fix-off=%d" % (c1["failed_to_find"], c2["failed_to_find"]))
    # Path selection: fix ON uses per-slot evict-restore, NOT the old bulk clear; fix OFF vice versa.
    if c1["failed_to_find"] > 0:
        check("fix-on: uses per-slot evict-restore (not old bulk clear)",
              c1["kv_evict_restore"] >= 1 and c1["old_retry"] == 0,
              "kv_evict_restore=%d old_retry=%d" % (c1["kv_evict_restore"], c1["old_retry"]))
    if c2["failed_to_find"] > 0:
        check("fix-off-env: uses old bulk clear (not per-slot evict)",
              c2["old_retry"] >= 1 and c2["kv_evict_restore"] == 0,
              "old_retry=%d kv_evict_restore=%d" % (c2["old_retry"], c2["kv_evict_restore"]))
    # No crash-level error in either case.
    check("fix-on: no 'restore failed after evicting' fatal", c1["restore_err"] == 0, "restore_err=%d" % c1["restore_err"])

    # Evicted slot is archived (prompt_save), nothing lost.
    check("fix-on: evicted slot archived (not without-archiving)",
          c1["archived"] >= 1 and c1["without_archiving"] == 0,
          "archived=%d without_archiving=%d" % (c1["archived"], c1["without_archiving"]))
    # No queued task cancelled (client-timeout disconnect is the real cancel trigger and cannot be
    # reproduced in this fast serial test; the production-form test covers the full chain).
    check("fix-on: no task cancel", c1["cancel_task"] == 0, "cancel=%d" % c1["cancel_task"])
    check("fix-off-env: no task cancel", c2["cancel_task"] == 0, "cancel=%d" % c2["cancel_task"])

    npass = sum(1 for _, ok, _ in results if ok)
    print("\n===== SUMMARY: %d/%d PASS =====" % (npass, len(results)))
    for name, ok, detail in results:
        print(("  PASS " if ok else "  FAIL ") + name + ((" | " + detail) if detail else ""))
    # dump the fix-on log tail for diagnosis
    print("\n----- fix-on log tail (restore-related) -----")
    for line in c1["log"].splitlines():
        if any(k in line for k in ("failed to find", "kv-evict-restore", "restore failed", "retrying prompt restore", "zero-copy", "selected slot", "admitted", "defer")):
            print("  " + line[-200:])
    sys.exit(0 if npass == len(results) else 1)

if __name__ == "__main__":
    main()