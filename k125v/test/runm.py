# runm.py OUTTIME cmd...: run cmd, write "wall s, peak RSS of the child (MB), exit status" to OUTTIME
import sys, subprocess, time, resource
t = time.time(); r = subprocess.call(sys.argv[2:])
open(sys.argv[1], "w").write("%.1f s %.0f MB exit %d\n" % (time.time() - t, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024, r))
sys.exit(r)
