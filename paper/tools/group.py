import re, sys
def group_file(src, dst):
    s = open(src, encoding="utf-8").read(); before = s
    i = s.index(r"\begin{document}"); head, body = s[:i], s[i:]
    protect = re.compile(r"\\(?:texttt|cite|label|cref|Cref|eqref|url|bibliography|bibliographystyle)(?:\[[^\]]*\])?\{[^}]*\}")
    def group(m):
        d = m.group(0); out = ""
        while len(d) > 3: out = r"\," + d[-3:] + out; d = d[:-3]
        return d + out
    num = re.compile(r"(?<![A-Za-z\d.\\])\d{5,}(?!\d)")
    parts, last, n = [], 0, 0
    for m in protect.finditer(body):
        seg, k = num.subn(group, body[last:m.start()]); n += k; parts += [seg, m.group(0)]; last = m.end()
    seg, k = num.subn(group, body[last:]); n += k; parts.append(seg)
    s2 = head + "".join(parts)
    if re.sub(r"(?<=\d)\\,(?=\d)", "", s2) != before: sys.exit("grouping changed something else")
    open(dst, "w", encoding="utf-8").write(s2); print("numbers grouped:", n)
if __name__ == "__main__": group_file(sys.argv[1], sys.argv[2])
