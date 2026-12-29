"""696. Count Binary Substrings"""

PROBLEM = dict(
    num=696,
    slug='count-binary-substrings',
    title='Count Binary Substrings',
    diff='Easy',
    topic='Strings',
    spec=r"""
Count the substrings of a binary string `s` that have equally many 0s and 1s with all 0s together and all 1s together. Repeated substrings count each time.

**Example**
```
"00110011" → 6   (0011, 01, 1100, 10, 0011, 01)
"10101"    → 4
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static CountBinarySubstrings solution;

TEST(examples) {
    expectEqual(6, solution.countBinarySubstrings("00110011"));
    expectEqual(4, solution.countBinarySubstrings("10101"));
    expectEqual(0, solution.countBinarySubstrings("000"));
    expectEqual(3, solution.countBinarySubstrings("00011111"));
}
""",
    versions=[
        dict(
            name='Expand around every border',
            idea='At each place where the digit changes, expand outwards while both sides stay uniform.',
            approach=r"""
**Expand.** Every valid substring is centred on a border. From each border step left and right as long as the characters match the two sides.

* Time: **O(n)** — in total the expansions cannot exceed the run lengths; each is at most O(n).
* Space: **O(1)**
""",
            code=r"""
class CountBinarySubstrings {
public:
    int countBinarySubstrings(const std::string& s) {
        int total = 0;
        for (int i = 1; i < std::ssize(s); ++i) {
            char left = s[i - 1], right = s[i];
            if (left == right) continue;
            for (int a = i - 1, b = i; a >= 0 && b < std::ssize(s) && s[a] == left && s[b] == right; --a, ++b) ++total;
        }
        return total;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  let t = 0; A.step('Look for places where the digit changes.', A.chars('s', s));
  for (let i = 1; i < s.length; i++) { if (s[i] === s[i - 1]) continue; for (let a = i - 1, b = i; a >= 0 && b < s.length && s[a] === s[i - 1] && s[b] === s[i]; a--, b++) { t++; A.step(`"${s.slice(a, b + 1)}" is balanced.`, A.chars('s', s, { range: [a, b], hl: { [a]: 'ok', [b]: 'ok' } }), A.vars({ total: t })); } }
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Pairs of digits', '"00110011"', () => run('00110011'));
""",
        ),
        dict(
            name='Compare neighbouring runs',
            idea='Two neighbouring runs of lengths a and b contain exactly min(a, b) valid substrings.',
            approach=r"""
**Runs.** A valid substring sits across one border between runs, taking the same number of characters from each side, from 1 up to the shorter run. So add
`min(previous run, current run)` at every border. Only the last two run lengths are needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class CountBinarySubstrings {
public:
    int countBinarySubstrings(const std::string& s) {
        int previous = 0, current = 1, total = 0;
        for (int i = 1; i < std::ssize(s); ++i) {
            if (s[i] == s[i - 1]) ++current;
            else {
                total += std::min(previous, current);
                previous = current;
                current = 1;
            }
        }
        return total + std::min(previous, current);
    }
};
""",
            trace=r"""
function run(s) {
  const R = s.match(/0+|1+/g); let at = 0, t = 0; A.step(`Split into runs: ${R.join(' | ')}.`, A.chars('s', s), A.arr('run lengths', R.map(r => r.length)));
  R.forEach((r, i) => { if (i) { const p = R[i - 1].length, m = Math.min(p, r.length); t += m; A.step(`Border between "${R[i - 1]}" and "${r}": ${m} substring${m === 1 ? '' : 's'}.`, A.chars('s', s, { range: [at - m, at + m - 1], hl: { [at - 1]: 'cur', [at]: 'cur' } }), A.arr('run lengths', R.map(x => x.length), { hl: { [i - 1]: 'sel', [i]: 'sel' } }), A.vars({ total: t })); } at += r.length; });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Pairs of digits', '"00110011"', () => run('00110011'));
A.scenario('Uneven runs', '"0001111100"', () => run('0001111100'));
""",
        ),
    ],
)
