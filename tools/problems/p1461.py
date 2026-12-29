"""1461. Check If a String Contains All Binary Codes of Size K"""

PROBLEM = dict(
    num=1461,
    slug='check-if-a-string-contains-all-binary-codes-of-size-k',
    title='Check If a String Contains All Binary Codes of Size K',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return whether every binary code of length `k` is a substring of the binary string `s`.

**Example**
```
"00110110", k = 2 → true
"0110", k = 1     → true
"0110", k = 2     → false   (00 is missing)
```

**Constraints**
* `1 <= s.length <= 5 * 10^5`, `1 <= k <= 20`
""",
    test=r"""
static AllBinaryCodes solution;

TEST(examples) {
    expectTrue(solution.hasAllCodes("00110110", 2));
    expectTrue(solution.hasAllCodes("0110", 1));
    expectFalse(solution.hasAllCodes("0110", 2));
    expectFalse(solution.hasAllCodes("0", 20));
    expectFalse(solution.hasAllCodes("0000000000", 3));
}
""",
    versions=[
        dict(
            name='Set of substrings',
            idea='Collect all substrings of length k and compare their number with 2^k.',
            approach=r"""
**Hash set.** Only binary codes can occur, so it is enough to count the different ones.

* Time: **O(n · k)** — every substring is cut and hashed.
* Space: **O(2^k · k)** — the stored substrings.
""",
            code=r"""
class AllBinaryCodes {
public:
    bool hasAllCodes(const std::string& s, int k) {
        MyHashSet<std::string> codes;
        for (int i = 0; i + k <= std::ssize(s); ++i) codes.insert(s.substr(i, k));
        return std::ssize(codes) == 1 << k;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s, k) {
  const S = new Set(); A.step(`Collect all substrings of length ${k}.`, A.chars('s', s)); for (let i = 0; i + k <= s.length; i++) { const t = s.slice(i, i + k), n = !S.has(t); S.add(t); A.step(`"${t}" is ${n ? 'new' : 'already in the set'}.`, A.chars('s', s, { range: [i, i + k - 1] }), A.arr('codes', [...S], { noIdx: true, hl: { [[...S].indexOf(t)]: n ? 'ok' : 'sel' } })); } const o = S.size === 1 << k; A.step(`${S.size} different codes, needed: ${1 << k}.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('All codes occur', 'k = 2', () => run('00110110', 2));
A.scenario('A code is missing', 'k = 2', () => run('0110', 2));
""",
        ),
        dict(
            name='Rolling number',
            idea='The code in the window is a number; one shift moves the window by one character.',
            approach=r"""
**Window as an integer.** Shift the number left, add the new bit and cut off everything above `k` bits. Mark the number as seen and count new ones; there are `2^k` in total.

* Time: **O(n + 2^k)** — constant work per character.
* Space: **O(2^k)** — one mark per code. If `2^k > n`, the answer is false anyway.
""",
            code=r"""
class AllBinaryCodes {
public:
    bool hasAllCodes(const std::string& s, int k) {
        int codes = 1 << k, missing = codes, window = 0;
        if (std::ssize(s) - k + 1 < codes) return false;
        std::vector<bool> seen(codes);
        for (int i = 0; i < std::ssize(s); ++i) {
            window = ((window << 1) | (s[i] - '0')) & (codes - 1);
            if (i < k - 1 || seen[window]) continue;
            seen[window] = true;
            if (--missing == 0) return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(s, k) {
  const M = 1 << k, S = new Array(M).fill(''); let w = 0, m = M; const V = (i, c) => [A.chars('s', s, { range: [i - k + 1, i], hl: { [i]: 'cur' } }), A.arr('seen', S, { hl: { [w]: c } }), A.vars({ window: w, missing: m })]; A.step(`There are ${M} codes of length ${k}.`, A.chars('s', s), A.arr('seen', S)); for (let i = 0; i < s.length; i++) { w = ((w << 1) | +s[i]) & (M - 1); if (i < k - 1) continue; const n = !S[w]; if (n) { S[w] = '✓'; m--; } A.step(`${s.slice(i - k + 1, i + 1)} is ${w}: ${n ? 'new' : 'already seen'}.`, V(i, n ? 'ok' : 'sel')); if (!m) break; } A.step(m ? `${m} code${m > 1 ? 's are' : ' is'} missing.` : 'All codes were found.', A.arr('seen', S, { hl: Object.fromEntries(S.map((x, i) => [i, x ? 'ok' : 'bad'])) }), A.text('Result', !m, m ? 'bad' : 'ok'));
}
A.scenario('All codes occur', 'k = 2', () => run('00110110', 2));
A.scenario('Codes are missing', 'k = 3', () => run('0011010111', 3));
""",
        ),
    ],
)
