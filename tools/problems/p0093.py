"""93. Restore IP Addresses"""

PROBLEM = dict(
    num=93,
    slug='restore-ip-addresses',
    title='Restore IP Addresses',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Return every valid IPv4 address that can be formed by inserting three dots into the digit string `s` (no reordering or removal). A valid part
is 0–255 with no leading zeros.

**Example**
```
"25525511135" → ["255.255.11.135","255.255.111.35"]
"0000"        → ["0.0.0.0"]
"101023"      → ["1.0.10.23","1.0.102.3","10.1.0.23","10.10.2.3","101.0.2.3"]
```

**Constraints**
* `1 <= s.length <= 20`
""",
    test=r"""
static RestoreIPAddresses solution;

TEST(examples) {
    expectEqual({"255.255.11.135", "255.255.111.35"}, solution.restoreIpAddresses("25525511135"));
    expectEqual({"0.0.0.0"}, solution.restoreIpAddresses("0000"));
    expectEqual({"1.0.10.23", "1.0.102.3", "10.1.0.23", "10.10.2.3", "101.0.2.3"},
                solution.restoreIpAddresses("101023"));
}
""",
    versions=[
        dict(
            name='Three nested loops',
            idea='Choose the length of each of the first three parts; the fourth takes the rest.',
            approach=r"""
**Brute force.** Each part has one to three digits, so there are only 27 combinations of lengths. Build the four parts for each one and test all of them.

* Time: **O(1)** — 27 combinations with at most 12 digits.
* Space: **O(1)** — four short parts, besides the result.
""",
            code=r"""
class RestoreIPAddresses {
public:
    std::vector<std::string> restoreIpAddresses(const std::string& s) {
        std::vector<std::string> out;
        int n = std::ssize(s);
        for (int a = 1; a <= 3; ++a) {
            for (int b = a + 1; b <= a + 3; ++b) {
                for (int c = b + 1; c <= b + 3 && c < n; ++c) {
                    std::vector<std::string> parts{s.substr(0, a), s.substr(a, b - a), s.substr(b, c - b), s.substr(c)};
                    if (std::all_of(parts.begin(), parts.end(), valid)) {
                        out.push_back(parts[0] + "." + parts[1] + "." + parts[2] + "." + parts[3]);
                    }
                }
            }
        }
        return out;
    }

private:
    static bool valid(const std::string& part) {
        if (part.size() > 3 || (part.size() > 1 && part[0] == '0')) return false;
        return std::stoi(part) <= 255;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(s) {
  const O = [], n = s.length; A.step('Try all lengths for the first three parts.', A.chars('s', s)); let sk = 0; for (let a = 1; a <= 3; a++) for (let b = a + 1; b <= a + 3; b++) for (let c = b + 1; c <= b + 3 && c < n; c++) { const P = [s.slice(0, a), s.slice(a, b), s.slice(b, c), s.slice(c)]; if (P[3].length > 3) { sk++; continue; } const k = P.findIndex(p => (p.length > 1 && p[0] === '0') || +p > 255); if (k < 0) O.push(P.join('.')); A.step(k < 0 ? `${P.join('.')} is valid.` : `${P.join('.')}: ${P[k]} ${+P[k] > 255 ? 'is above 255' : 'has a leading zero'}.`, A.arr('parts', P, { hl: k < 0 ? { 0: 'ok', 1: 'ok', 2: 'ok', 3: 'ok' } : { [k]: 'bad' } }), A.arr('found', O, { noIdx: true })); } A.step(`${sk} more combination${sk === 1 ? '' : 's'} had too many digits for the last part.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Eleven digits', '25525511135', () => run('25525511135'));
A.scenario('Zeros', '101023', () => run('101023'));
""",
        ),
        dict(
            name='Backtracking over four parts',
            idea='Choose 1–3 digits for each of the four parts, rejecting parts above 255 or with leading zeros.',
            approach=r"""
**Backtracking.** At part `p` from index `i`, try lengths 1–3; skip if not enough digits remain for the other parts, if the part has a
leading zero, or if it exceeds 255. After four parts, accept if all digits were used.

* Time: **O(1)** — at most 3⁴ = 81 combinations.
* Space: **O(1)** — four parts of recursion.
""",
            code=r"""
class RestoreIPAddresses {
public:
    std::vector<std::string> restoreIpAddresses(const std::string& s) {
        std::vector<std::string> out;
        std::vector<std::string> parts;
        backtrack(s, 0, parts, out);
        return out;
    }

private:
    void backtrack(const std::string& s, int i, std::vector<std::string>& parts, std::vector<std::string>& out) {
        if (std::ssize(parts) == 4) {
            if (i == std::ssize(s)) out.push_back(join(parts, "."));
            return;
        }
        for (int len = 1; len <= 3 && i + len <= std::ssize(s); ++len) {
            std::string part = s.substr(i, len);
            if ((std::ssize(part) > 1 && part[0] == '0') || std::stoi(part) > 255) break;
            parts.push_back(part);
            backtrack(s, i + len, parts, out);
            parts.pop_back();
        }
    }
};
""",
            trace=r"""
function run(s) {
  const out = [], parts = [];
  (function bt(i) {
    if (parts.length === 4) { if (i === s.length) { out.push(parts.join('.')); A.step(`All four parts used every digit: ${parts.join('.')}.`, A.arr('parts', parts, { hl: { 0: 'ok', 1: 'ok', 2: 'ok', 3: 'ok' } }), A.arr('addresses', out)); } return; }
    for (let len = 1; len <= 3 && i + len <= s.length; len++) {
      const p = s.slice(i, i + len);
      if ((p.length > 1 && p[0] === '0') || +p > 255) { A.step(`"${p}" is not a valid part (${p[0] === '0' ? 'leading zero' : 'above 255'}).`, A.chars('s', s, { range: [i, i + len - 1], hl: { [i]: 'bad' } }), A.arr('parts', parts)); break; }
      parts.push(p); bt(i + len); parts.pop();
    }
  })(0);
  A.step(`${out.length} valid address${out.length === 1 ? '' : 'es'}.`, A.arr('addresses', out));
}
A.scenario('Classic', 's = "25525511135"', () => run('25525511135'));
""",
        ),
    ],
)
