# profile the old pipeline pieces (monkeypatch timing around stages)
import sys, time, runpy
import cProfile, pstats
sys.argv=["span_search_c.py"]+sys.argv[1:]
cProfile.run("runpy.run_path('span_search_c.py',run_name='__main__')","prof.out")
s=pstats.Stats("prof.out"); s.sort_stats("tottime").print_stats(15)
