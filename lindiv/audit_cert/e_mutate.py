#!/usr/bin/env python3
"""Audit (docs/audit_cert.md), part e: cert_check.py on damaged files.

Base: the lines of out5c/c_1000000_2000000.txt with 1070000 <= ell < 1071000 (contains the line 1070011, which
has an exceptional layer).  Every mutation is written to tmp/mut/NAME.txt and cert_check.py is run on it twice
(python3 and python3 -O).  Reported: last line of the output, exit status, and whether the two runs agree.
"expected" is what a sound checker must answer for the claim of the header of cert_check.py:
  FAIL  = the file no longer has the stated shape, or a checked condition is false;
  PASS* = the mutation changes only something that cert_check.py does not check without --units (documented).
usage: e_mutate.py   (run from lindiv/audit_cert)
"""
import os, subprocess, sys, gzip
from gmpy2 import is_prime

LO, HI = 1070000, 1071000
base = [ln for ln in open("../out5c/c_1000000_2000000.txt") if LO <= int(ln.split()[0]) < HI]
os.makedirs("tmp/mut", exist_ok=True)


def fields(ln):
    head, tail = ln.rstrip("\n").split(" |")
    return head.split(), tail.split()


def join(h, c):
    return " ".join(h) + " |" + ("" if not c else " " + " ".join(c)) + "\n"


def next_R(ell, nc, R):
    F = 2 * ell * 5 ** nc
    k = (R - 1) // F + 1
    while not is_prime(1 + k * F):
        k += 1
    return 1 + k * F


iexc = next(i for i, ln in enumerate(base) if ln.startswith("1070011 "))
i0 = 5                                   # an ordinary line
h0, c0 = fields(base[i0]); he, ce = fields(base[iexc])
ell0, s0, f0, nold0, nc0, R0 = (int(x) for x in h0[:6])
elle, nce, Re = int(he[0]), int(he[4]), int(he[5])
muts = []


def mut(name, expected, lines, lo=LO, hi=HI, extra=()):
    muts.append((name, expected, lines, lo, hi, list(extra)))


def repl(i, ln):
    return base[:i] + [ln] + base[i + 1:]


mut("00_base", "PASS", base)
mut("01_line_missing", "FAIL", base[:i0] + base[i0 + 1:])
mut("02_line_duplicated", "FAIL", base[:i0 + 1] + base[i0:])
mut("03_same_file_twice", "FAIL", base, extra=["tmp/mut/00_base.txt"])
mut("04_empty_file", "FAIL", [])
mut("05_only_blank_lines", "FAIL", ["\n", "  \n"])
mut("06_range_wider_than_file", "FAIL", base, hi=HI + 100)
mut("07_range_narrower_than_file", "FAIL", base, hi=HI - 100)
mut("08_nc_minus_1", "FAIL", repl(i0, join(h0[:4] + [str(nc0 - 1)] + h0[5:], c0)))
mut("09_nc_plus_1", "FAIL", repl(i0, join(h0[:4] + [str(nc0 + 1)] + h0[5:], c0)))
mut("10_nc_plus_1_first_cfg_dropped", "FAIL", repl(i0, join(h0[:4] + [str(nc0 + 1)] + h0[5:], c0[1:])))
mut("11_nc_minus_1_first_cfg_repeated", "FAIL or PASS (a real certificate if the triple also works for nc - 1)", repl(i0, join(h0[:4] + [str(nc0 - 1)] + h0[5:], c0[:1] + c0)))
mut("12_nc_below_2s", "FAIL", repl(i0, join(h0[:4] + [str(2 * s0 - 1)] + h0[5:], ["1:1:2"] * (nold0 - 2 * s0 + 1))))
mut("13_nc_equal_nold_no_cfg_R_unchanged", "FAIL", repl(i0, join(h0[:4] + [str(nold0)] + h0[5:], [])))
mut("14_nold_plus_1", "FAIL", repl(i0, join(h0[:3] + [str(nold0 + 1)] + h0[4:], c0 + c0[-1:])))
mut("15_nold_minus_1", "FAIL", repl(i0, join(h0[:3] + [str(nold0 - 1)] + h0[4:], c0[:-1])))
mut("16_s_changed", "FAIL", repl(i0, join(h0[:1] + [str(s0 + 1)] + h0[2:], c0)))
mut("17_f_changed", "FAIL", repl(i0, join(h0[:2] + [str(3 - f0 if f0 < 3 else 2)] + h0[3:], c0)))
mut("18_R_plus_1", "FAIL", repl(i0, join(h0[:5] + [str(R0 + 1)], c0)))
mut("19_R_plus_modulus_composite", "FAIL", None)
mut("20_R_next_prime_of_the_form", "PASS* (unit condition not recomputed)", repl(i0, join(h0[:5] + [str(next_R(ell0, nc0, R0))], c0)))
mut("21_R_is_1", "FAIL", repl(i0, join(h0[:5] + ["1"], c0)))
mut("22_R_prime_but_cofactor_too_large", "FAIL", None)
mut("23_cfg_d_plus_1", "FAIL or PASS (if still a configuration)", repl(i0, join(h0, [f"{int(c0[0].split(':')[0]) + 1}:" + c0[0].split(":", 1)[1]] + c0[1:])))
mut("24_cfg_rho0_plus_1", "FAIL or PASS (if still a configuration)", repl(i0, join(h0, [":".join([c0[0].split(":")[0], str(int(c0[0].split(":")[1]) + 1), c0[0].split(":")[2]])] + c0[1:])))
mut("25_cfg_K_minus_1", "FAIL", repl(i0, join(h0, [":".join(c0[0].split(":")[:2] + [str(int(c0[0].split(":")[2]) - 1)])] + c0[1:])))
mut("26_cfg_K_zero", "FAIL", repl(i0, join(h0, [":".join(c0[1].split(":")[:2] + ["0"])] + c0[1:])))
mut("27_cfg_two_swapped", "FAIL or PASS (if both still work)", repl(i0, join(h0, [c0[1], c0[0]] + c0[2:])))
mut("28_cfg_all_reversed", "FAIL", repl(i0, join(h0, c0[::-1])))
mut("29_cfg_one_missing", "FAIL", repl(i0, join(h0, c0[:-1])))
mut("30_cfg_one_extra", "FAIL", repl(i0, join(h0, c0 + c0[-1:])))
mut("31_cfg_four_numbers", "FAIL", repl(i0, join(h0, [c0[0] + ":1"] + c0[1:])))
mut("32_bar_missing", "FAIL", repl(i0, " ".join(h0 + c0) + "\n"))
mut("33_bar_before_R", "FAIL", repl(i0, " ".join(h0[:5] + ["|"] + h0[5:] + c0) + "\n"))
mut("34_bar_after_first_cfg", "FAIL", repl(i0, " ".join(h0 + c0[:1] + ["|"] + c0[1:]) + "\n"))
mut("35_bar_twice", "FAIL", repl(i0, " ".join(h0 + ["|"] + c0[:1] + ["|"] + c0[1:]) + "\n"))
mut("36_bar_at_the_end", "FAIL", repl(i0, " ".join(h0 + c0 + ["|"]) + "\n"))
mut("37_extra_line_FAIL", "FAIL", base + [f"FAIL {ell0 + 2}\n"])
mut("38_extra_line_garbage", "FAIL", base + ["hello world\n"])
mut("39_extra_line_prime_outside", "FAIL", base + [ln for ln in open("../out5c/c_1000000_2000000.txt") if ln.startswith("1071001 ") or ln.startswith("1071023 ")][:1])
mut("40_extra_line_composite_ell", "FAIL", base + [join([str(ell0 + 2)] + h0[1:], c0)])
mut("41_extra_line_ell_5", "FAIL", base + [join(["5"] + h0[1:], c0)], lo=3)
mut("42_ell_replaced_by_composite", "FAIL", repl(i0, join([str(ell0 + 2)] + h0[1:], c0)))
mut("43_exc_removed", "PASS* (unit condition not recomputed)", repl(iexc, join(he[:6], ce)))
mut("44_exc_layer_0", "FAIL", repl(iexc, join(he[:6] + ["0:" + he[6].split(":")[1]], ce)))
mut("45_exc_layer_nc", "FAIL", repl(iexc, join(he[:6] + [f"{nce}:" + he[6].split(":")[1]], ce)))
mut("46_exc_layer_repeated", "FAIL", repl(iexc, join(he[:7] + [he[6]], ce)))
mut("47_exc_Rprime_plus_1", "FAIL", repl(iexc, join(he[:6] + [he[6].split(":")[0] + ":" + str(int(he[6].split(":")[1]) + 1)], ce)))
mut("48_exc_other_layer", "PASS* (unit condition not recomputed)", repl(iexc, join(he[:6] + ["2:" + he[6].split(":")[1]], ce)))
mut("49_exc_after_bar", "FAIL", repl(iexc, join(he[:6], [he[6]] + ce)))
mut("50_exc_added_to_ordinary_line", "PASS* (unit condition not recomputed)", repl(i0, join(h0 + [f"1:{next_R(ell0, nc0, R0)}"], c0)))
mut("51_numbers_with_plus_sign_and_underscore", "FAIL (shape) -- int() accepts them", repl(i0, join(["+" + h0[0], h0[1], h0[2], h0[3], h0[4], h0[5][:3] + "_" + h0[5][3:]], c0)))
mut("52_negative_rho0", "FAIL", repl(i0, join(h0, [":".join([c0[0].split(":")[0], "-1", c0[0].split(":")[2]])] + c0[1:])))
mut("53_line_truncated_in_the_middle", "FAIL", repl(i0, base[i0][: len(base[i0]) // 2] + "\n"))
mut("54_last_line_truncated_after_a_cfg", "FAIL", base[:-1] + [" ".join(base[-1].split()[:-1]) + "\n"])
mut("55_two_lines_joined", "FAIL", base[:i0] + [base[i0].rstrip("\n") + " " + base[i0 + 1]] + base[i0 + 2:])

# 19: R + k * modulus composite ; 22: a prime R = 1 mod 2 ell 5^nc with (R - 1)/F >= F
F0 = 2 * ell0 * 5 ** nc0
k = 1
while is_prime(R0 + k * F0):
    k += 1
kk = F0
while not is_prime(1 + kk * F0):
    kk += 1
for j, m in enumerate(muts):
    if m[0].startswith("19_"):
        muts[j] = (m[0], m[1], repl(i0, join(h0[:5] + [str(R0 + k * F0)], c0)), m[3], m[4], m[5])
    if m[0].startswith("22_"):
        muts[j] = (m[0], m[1], repl(i0, join(h0[:5] + [str(1 + kk * F0)], c0)), m[3], m[4], m[5])


def run(opt, path, lo, hi, extra, more=()):
    cmd = [sys.executable] + opt + ["../cert_check.py", "5", str(lo), str(hi), path] + extra + list(more)
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.strip().split("\n")
    return (out[-1] if out and out[-1] else "(no output)") if not r.stderr else "(error) " + r.stderr.strip().split("\n")[-1][:80], r.returncode, r.stdout


print(f"base: {len(base)} lines, [{LO},{HI}); ordinary line ell = {ell0} (s={s0}, nc={nc0}, nold={nold0}); line with an exceptional layer ell = {elle}")
print(f"{'mutation':46s} {'expected':16s} {'python3':22s} {'python3 -O':22s} same output")
unexpected = []
for name, expected, lines, lo, hi, extra in muts:
    path = f"tmp/mut/{name}.txt"
    with open(path, "w") as g:
        g.writelines(lines)
    a = run([], path, lo, hi, extra); b = run(["-O"], path, lo, hi, extra)
    va = f"{a[0][:14]} / exit {a[1]}"; vb = f"{b[0][:14]} / exit {b[1]}"
    same = a[2] == b[2] and a[1] == b[1]
    print(f"{name:46s} {expected[:16]:16s} {va:22s} {vb:22s} {same}")
    passed = a[0] == "PASS" and a[1] == 0
    if (expected == "FAIL" and passed) or (expected == "PASS" and not passed) or not same or ((a[0] == "PASS") != (a[1] == 0)):
        unexpected.append(name)
# --units on the three PASS* mutations: all lines recomputed with the generator's implementation
for name in ("00_base", "20_R_next_prime_of_the_form", "43_exc_removed", "48_exc_other_layer", "50_exc_added_to_ordinary_line"):
    a = run([], f"tmp/mut/{name}.txt", LO, HI, [], ["--units", "1000"])
    print(f"--units 1000 (all {len(base)} lines) on {name}: {a[0]} / exit {a[1]}; " + a[2].strip().split("\n")[-2][:120])
# gz input
with gzip.open("tmp/mut/00_base.txt.gz", "wt") as g:
    g.writelines(base)
a = run([], "tmp/mut/00_base.txt.gz", LO, HI, [])
print(f"gzip input of the base: {a[0]} / exit {a[1]}")
print("mutations with an unexpected outcome:", unexpected)
