"""Run a checkout's own tests/run.py pooled, logging each test's duration. Usage: timed_run.py <checkout> <out dir>"""
import os, sys, unittest
# Workers are spawned and import this file as __mp_main__, so the patch reaches each of them.
def add_duration(self, test, elapsed):
    with open(os.path.join(os.environ["TIMED_OUT"], "%d.tsv" % os.getpid()), "a", encoding="utf-8") as f:
        f.write("%.3f\t%s\n" % (elapsed, test.id()))
unittest.TestResult.addDuration = add_duration
if __name__ == "__main__":
    checkout, out = sys.argv[1:3]
    os.makedirs(out)
    os.environ["TIMED_OUT"] = out
    os.chdir(checkout)
    sys.path.insert(0, os.path.join(checkout, "tests"))
    import run
    sys.exit(run.main([]))
