#!/bin/bash
# stops the auditor's own run for ell = 3376853 after the layer n = 23 has been decided (layers 24..41 are covered by configurations, see the report)
cd "$(dirname "$0")"
while ! grep -q "ell=3376853 n=23 " out/c_s8.err; do sleep 2; done
kill "$1"; date > out/c_s8.stopped_after_n23
