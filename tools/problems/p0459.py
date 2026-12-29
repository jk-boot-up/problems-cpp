"""459. Repeated Substring Pattern"""

PROBLEM = dict(
    num=459,
    slug='repeated-substring-pattern',
    title='Repeated Substring Pattern',
    diff='Easy',
    topic='String',
    spec=r"""
Return `true` if `s` can be built by repeating one of its substrings two or more times.

**Example**
```
"abab"         → true   ("ab" × 2)
"aba"          → false
"abcabcabcabc" → true
```

**Constraints**
* `1 <= s.length <= 10^4`
""",
    test=r"""
static RepeatedSubstringPattern solution;

static void check(const std::string& s, bool expected) { expectEqual(expected, solution.repeatedSubstringPattern(s)); }

TEST(checkTable) {
    check("abab", true);
    check("aba", false);
    check("abcabcabcabc", true);
    check("a", false);
    check("aa", true);
    check("abac", false);
    check("abaababaab", true);
    check("aabaaba", false);
}
""",
    versions=[
        dict(
            name='Doubled-string trick',
            idea='s is a repetition iff it appears inside (s + s) with the first and last characters removed.',
            approach=r"""
**Rotation.** If `s` is built from a repeated block, rotating it by the block length gives `s` back, so `s` occurs inside `s + s` at a
position other than `0` and `n`. Cutting off the first and last characters removes exactly those two trivial matches.

* Time: **O(n²)** — `std::string::find` worst case (O(n) with a linear matcher).
* Space: **O(n)** — the doubled string.
""",
            code=r"""
class RepeatedSubstringPattern {
public:
    bool repeatedSubstringPattern(const std::string& s) {
        std::string doubled = s + s;
        return doubled.substr(1, doubled.size() - 2).find(s) != std::string::npos;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  const d = s + s, cut = d.slice(1, -1), at = cut.indexOf(s);
  A.step('Double the string.', A.chars('s + s', d));
  A.step('Drop the first and last characters, removing the two trivial copies of s.', A.chars('trimmed', cut));
  A.step(at >= 0 ? `s appears at position ${at + 1} of s + s: rotating by ${at + 1} gives s back.` : 's does not appear: no rotation reproduces it.', A.chars('trimmed', cut, at >= 0 ? { range: [at, at + s.length - 1] } : {}));
  A.step(at >= 0 ? 'So s is a repeated pattern.' : 'So s is not a repeated pattern.', A.text('Result', String(at >= 0), at >= 0 ? 'ok' : 'bad'));
}
A.scenario('Repeats', '"abab"', () => run('abab'));
A.scenario('Does not repeat', '"aba"', () => run('aba'));
""",
        ),
        dict(
            name='KMP prefix function',
            idea='The KMP failure function gives the shortest period; the string repeats iff that period divides its length.',
            approach=r"""
**Shortest period.** `lps[i]` is the length of the longest proper prefix of `s[0..i]` that is also a suffix. For the whole string,
`p = n - lps[n-1]` is its shortest period. `s` is a repetition iff `lps[n-1] > 0` and `n % p == 0`.

* Time: **O(n)** — building `lps`.
* Space: **O(n)** — the table.
""",
            code=r"""
class RepeatedSubstringPattern {
public:
    bool repeatedSubstringPattern(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> lps(n);
        for (int i = 1, len = 0; i < n;) {
            if (s[i] == s[len]) lps[i++] = ++len;
            else if (len > 0) len = lps[len - 1];
            else lps[i++] = 0;
        }
        int border = lps[n - 1];
        return border > 0 && n % (n - border) == 0;
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, lps = new Array(n).fill(0);
  A.step('lps[i]: the longest proper prefix of s[0..i] that is also its suffix.', A.chars('s', s), A.arr('lps', lps));
  for (let i = 1, len = 0; i < n;) {
    if (s[i] === s[len]) { lps[i] = ++len; A.step(`s[${i}] = '${s[i]}' matches s[${len - 1}]: lps[${i}] = ${len}.`, A.chars('s', s, { hl: { [i]: 'ok', [len - 1]: 'cur' } }), A.arr('lps', lps, { hl: { [i]: 'ok' } })); i++; }
    else if (len) len = lps[len - 1];
    else { lps[i] = 0; A.step(`s[${i}] = '${s[i]}' starts no border: lps[${i}] = 0.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.arr('lps', lps, { hl: { [i]: 'bad' } })); i++; }
  }
  const b = lps[n - 1], p = n - b, ok = b > 0 && n % p === 0;
  A.step(`Border of the whole string: ${b}, so the shortest period is ${n} − ${b} = ${p}.`, A.chars('s', s, { range: [0, p - 1] }), A.vars({ border: b, period: p, length: n }));
  A.step(ok ? `${n} is a multiple of ${p}: "${s.slice(0, p)}" repeated ${n / p} times.` : `${b === 0 ? 'No border at all' : `${n} is not a multiple of ${p}`}, so s is not a repetition.`, A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Repeats', '"abcabcabc"', () => run('abcabcabc'));
A.scenario('Does not repeat', '"abaababa"', () => run('abaababa'));
""",
        ),
    ],
)
