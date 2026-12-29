"""1358. Number of Substrings Containing All Three Characters"""

PROBLEM = dict(
    num=1358,
    slug='number-of-substrings-containing-all-three-characters',
    title='Number of Substrings Containing All Three Characters',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
`s` consists of `a`, `b` and `c`. Return how many substrings contain each of the three letters at least once.

**Example**
```
"abcabc" → 10
"aaacb"  → 3
"abc"    → 1
```

**Constraints**
* `3 <= s.length <= 5 * 10^4`
""",
    test=r"""
static SubstringsWithAllThree solution;

TEST(examples) {
    expectEqual(10, solution.numberOfSubstrings("abcabc"));
    expectEqual(3, solution.numberOfSubstrings("aaacb"));
    expectEqual(1, solution.numberOfSubstrings("abc"));
    expectEqual(0, solution.numberOfSubstrings("aabb"));
}
""",
    versions=[
        dict(
            name='Extend from every start',
            idea='For each start, find the first end with all three letters; all longer ones count too.',
            approach=r"""
**Shortest valid end.** Once the substring from `i` to `j` has all letters, every extension has them as well: `n - j` substrings.

* Time: **O(n²)** — a scan per start.
* Space: **O(1)**
""",
            code=r"""
class SubstringsWithAllThree {
public:
    int numberOfSubstrings(const std::string& s) {
        int n = std::ssize(s), count = 0;
        for (int i = 0; i < n; ++i) {
            int seen = 0;
            for (int j = i; j < n; ++j) {
                seen |= 1 << (s[j] - 'a');
                if (seen < 7) continue;
                count += n - j;
                break;
            }
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  const n = s.length; let c = 0; A.step('Find the shortest valid substring for each start.', A.chars('s', s)); for (let i = 0; i < n; i++) { let j = i; const S = new Set(); while (j < n && S.add(s[j]).size < 3) j++; if (j < n) { c += n - j; A.step(`From ${i}: complete at ${j}, so ${n - j} ends are possible.`, A.chars('s', s, { range: [i, j], hl: Object.fromEntries([...Array(n - j).keys()].map(k => [j + k, 'ok'])) }), A.vars({ count: c })); } else A.step(`From ${i}: never complete.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.vars({ count: c })); } A.step(`${c} substrings.`, A.text('Result', c, 'ok'));
}
A.scenario('Repeating letters', '"abcabc"', () => run('abcabc'));
""",
        ),
        dict(
            name='Last position of each letter',
            idea='For each end, every start up to the smallest last position gives a valid substring.',
            approach=r"""
**Count by the right end.** Remember where `a`, `b` and `c` were seen last. A substring ending at `i` contains all three exactly if it starts at or before the smallest of these positions, so there are `min + 1` of them (0 while a letter is missing).

* Time: **O(n)** — constant work per letter.
* Space: **O(1)** — three positions.
""",
            code=r"""
class SubstringsWithAllThree {
public:
    int numberOfSubstrings(const std::string& s) {
        std::vector<int> last = {-1, -1, -1};
        int count = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            last[s[i] - 'a'] = i;
            count += 1 + std::min(last[0], std::min(last[1], last[2]));
        }
        return count;
    }
};
""",
            trace=r"""
function run(s) {
  const l = { a: -1, b: -1, c: -1 }; let n = 0; A.step('Remember the last position of each letter.', A.chars('s', s), A.map('last', l)); [...s].forEach((x, i) => { l[x] = i; const m = Math.min(l.a, l.b, l.c); n += m + 1; A.step(m < 0 ? `Ending at ${i}: a letter is still missing.` : `Ending at ${i}: every start from 0 to ${m} works, ${m + 1} more.`, A.chars('s', s, { hl: { ...Object.fromEntries([...Array(m + 1).keys()].map(k => [k, 'ok'])), [i]: 'cur' } }), A.map('last', l, { hl: x }), A.vars({ count: n })); }); A.step(`${n} substrings.`, A.text('Result', n, 'ok'));
}
A.scenario('Repeating letters', '"abcabc"', () => run('abcabc'));
A.scenario('Late letters', '"aaacb"', () => run('aaacb'));
""",
        ),
    ],
)
