"""1446. Consecutive Characters"""

PROBLEM = dict(
    num=1446,
    slug='consecutive-characters',
    title='Consecutive Characters',
    diff='Easy',
    topic='String',
    spec=r"""
Return the length of the longest substring that consists of only one letter.

**Example**
```
"leetcode"           → 2
"abbcccddddeeeeedcba" → 5
```

**Constraints**
* `1 <= s.length <= 500`
""",
    test=r"""
static PowerOfString solution;

TEST(examples) {
    expectEqual(2, solution.maxPower("leetcode"));
    expectEqual(5, solution.maxPower("abbcccddddeeeeedcba"));
    expectEqual(1, solution.maxPower("j"));
}
""",
    versions=[
        dict(
            name='Extend from each index',
            idea='Go to the right from every start as long as the letters are equal.',
            approach=r"""
**Brute force.** Every index is the start of a run once.

* Time: **O(n²)** — if all letters are equal.
* Space: **O(1)**
""",
            code=r"""
class PowerOfString {
public:
    int maxPower(const std::string& s) {
        int best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            int j = i;
            while (j < std::ssize(s) && s[j] == s[i]) ++j;
            best = std::max(best, j - i);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  let b = 0, w = 0; A.step('Extend from every start.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { let j = i; while (s[j] === s[i]) { j++; w++; } b = Math.max(b, j - i); A.step(`Start ${i}: ${j - i} equal letter${j - i > 1 ? 's' : ''}.`, A.chars('s', s, { range: [i, j - 1], hl: { [i]: 'cur' } }), A.vars({ best: b, comparisons: w })); } A.step(`Longest run: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Runs of different length', '"abbcccdd"', () => run('abbcccdd'));
""",
        ),
        dict(
            name='Length of the current run',
            idea='Count equal neighbours and start again at each change.',
            approach=r"""
**One counter.** If the letter equals the one before, the run grows by one; otherwise, a new run of length 1 begins. Keep the maximum.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class PowerOfString {
public:
    int maxPower(const std::string& s) {
        int best = 1, run = 1;
        for (int i = 1; i < std::ssize(s); ++i) {
            run = s[i] == s[i - 1] ? run + 1 : 1;
            best = std::max(best, run);
        }
        return best;
    }
};
""",
            trace=r"""
function run(s) {
  let b = 1, r = 1; A.step('The first letter is a run of length 1.', A.chars('s', s, { hl: { 0: 'cur' } }), A.vars({ run: r, best: b })); for (let i = 1; i < s.length; i++) { const e = s[i] === s[i - 1]; r = e ? r + 1 : 1; b = Math.max(b, r); A.step(e ? `${s[i]} again: length ${r}.` : `${s[i]} begins a new run.`, A.chars('s', s, { range: [i - r + 1, i], hl: { [i]: r === b && e ? 'ok' : 'cur' } }), A.vars({ run: r, best: b })); } A.step(`Longest run: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Runs of different length', '"abbcccdd"', () => run('abbcccdd'));
A.scenario('Short runs', '"leetcode"', () => run('leetcode'));
""",
        ),
    ],
)
