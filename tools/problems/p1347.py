"""1347. Minimum Number of Steps to Make Two Strings Anagram"""

PROBLEM = dict(
    num=1347,
    slug='minimum-number-of-steps-to-make-two-strings-anagram',
    title='Minimum Number of Steps to Make Two Strings Anagram',
    diff='Medium',
    topic='Counting',
    spec=r"""
In one step you may replace any character of `t`. `s` and `t` have the same length. Return the minimum number of steps to make `t` an anagram of `s`.

**Example**
```
s = "bab", t = "aba"            → 1
s = "leetcode", t = "practice"  → 5
s = "anagram", t = "mangaar"    → 0
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`, lowercase letters
""",
    test=r"""
static MinStepsAnagram solution;

TEST(examples) {
    expectEqual(1, solution.minSteps("bab", "aba"));
    expectEqual(5, solution.minSteps("leetcode", "practice"));
    expectEqual(0, solution.minSteps("anagram", "mangaar"));
    expectEqual(2, solution.minSteps("aa", "bb"));
}
""",
    versions=[
        dict(
            name='Cross out matching letters',
            idea='For each letter of s, find and remove one copy in t; what is left must be replaced.',
            approach=r"""
**Pair up.** Search every letter of `s` in what remains of `t` and delete it there. Letters without a partner need a step.

* Time: **O(n²)** — a search and deletion per letter.
* Space: **O(n)** — a copy of `t`.
""",
            code=r"""
class MinStepsAnagram {
public:
    int minSteps(const std::string& s, const std::string& t) {
        std::string left = t;
        for (char c : s) {
            int i = static_cast<int>(left.find(std::string(1, c)));
            if (i >= 0) left.erase(i, 1);
        }
        return std::ssize(left);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, t) {
  let l = t, n = 0; A.step('Pair each letter of s with one in t.', A.chars('s', s), A.chars('left in t', l)); [...s].forEach((c, i) => { const k = l.indexOf(c); if (k < 0) n++; A.step(k < 0 ? `'${c}' is not left in t: one replacement.` : `'${c}' found: cross it out.`, A.chars('s', s, { hl: { [i]: k < 0 ? 'bad' : 'ok' } }), A.chars('left in t', l || ' ', { hl: k < 0 ? {} : { [k]: 'ok' } }), A.vars({ steps: n })); if (k >= 0) l = l.slice(0, k) + l.slice(k + 1); }); A.step(`"${l}" is left over: ${n} steps.`, A.text('Result', n, 'ok'));
}
A.scenario('Five replacements', 'leetcode and practice', () => run('leetcode', 'practice'));
""",
        ),
        dict(
            name='Count the surplus',
            idea='Every letter that s has more often than t must be written once per missing copy.',
            approach=r"""
**Difference of counts.** Count up for `s` and down for `t`. A positive value means so many copies are missing in `t`. Each step fixes exactly one missing letter by replacing one that is in surplus, so the sum of positive values is the answer.

* Time: **O(n)** — two scans.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class MinStepsAnagram {
public:
    int minSteps(const std::string& s, const std::string& t) {
        std::vector<int> diff(26);
        for (int i = 0; i < std::ssize(s); ++i) {
            ++diff[s[i] - 'a'];
            --diff[t[i] - 'a'];
        }
        int steps = 0;
        for (int d : diff) steps += std::max(0, d);
        return steps;
    }
};
""",
            trace=r"""
function run(s, t) {
  const d = {}; A.step('Count letters of s up and letters of t down.', A.chars('s', s), A.chars('t', t)); [...s].forEach((c, i) => { d[c] = (d[c] || 0) + 1; d[t[i]] = (d[t[i]] || 0) - 1; A.step(`'${c}' from s: +1. '${t[i]}' from t: −1.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('t', t, { hl: { [i]: 'alt' } }), A.map('difference', d)); });
  const m = Object.entries(d).filter(e => e[1] > 0), r = m.reduce((a, e) => a + e[1], 0); A.step(r ? `Missing in t: ${m.map(e => `${e[1]} × '${e[0]}'`).join(', ')}.` : 'Nothing is missing.', A.map('difference', d)); A.step(`${r} step${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five replacements', 'leetcode and practice', () => run('leetcode', 'practice'));
A.scenario('One replacement', 'bab and aba', () => run('bab', 'aba'));
""",
        ),
    ],
)
