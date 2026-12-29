"""1163. Last Substring in Lexicographical Order"""

PROBLEM = dict(
    num=1163,
    slug='last-substring-in-lexicographical-order',
    title='Last Substring in Lexicographical Order',
    diff='Hard',
    topic='Two Pointers',
    spec=r"""
Return the substring of `s` that comes last in alphabetical order.

**Example**
```
"abab"     → "bab"
"leetcode" → "tcode"
```

**Constraints**
* `1 <= s.length <= 4 * 10^5`
""",
    test=r"""
static LastSubstring solution;

TEST(examples) {
    expectEqual("bab", solution.lastSubstring("abab"));
    expectEqual("tcode", solution.lastSubstring("leetcode"));
    expectEqual("zz", solution.lastSubstring("azbzz"));
    expectEqual("aaaa", solution.lastSubstring("aaaa"));
    expectEqual("cb", solution.lastSubstring("cacacb"));
}
""",
    versions=[
        dict(
            name='Compare all suffixes',
            idea='Keep the largest suffix while going through all starts.',
            approach=r"""
**Direct comparison.** Compare the suffix at every start with the best one, without copying.

* Time: **O(n²)** — `n` comparisons that may take O(n), for example with equal letters.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class LastSubstring {
public:
    std::string lastSubstring(const std::string& s) {
        int best = 0;
        for (int i = 1; i < std::ssize(s); ++i) {
            int k = 0;
            while (i + k < std::ssize(s) && s[i + k] == s[best + k]) ++k;
            if (i + k < std::ssize(s) && s[i + k] > s[best + k]) best = i;
        }
        return s.substr(best);
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  let b = 0; A.step('Start with the whole string.', A.chars('s', s), A.vars({ best: s })); for (let i = 1; i < s.length; i++) { const w = s.slice(i) > s.slice(b); if (w) b = i; A.step(`"${s.slice(i)}" ${w ? 'is larger: the new best' : 'is not larger'}.`, A.chars('s', s, { range: [i, s.length - 1], hl: { [i]: w ? 'ok' : 'cur' } }), A.vars({ best: s.slice(b) })); } A.step(`Last substring: "${s.slice(b)}".`, A.text('Result', s.slice(b), 'ok'));
}
A.scenario('Repeating pattern', '"cacacb"', () => run('cacacb'));
""",
        ),
        dict(
            name='Compare two candidates',
            idea='Keep the best start and a challenger; when they differ, whole blocks of starts can be skipped.',
            approach=r"""
**The answer is a suffix.** Extending a substring makes it larger, so only the start matters. Compare the suffixes at `best` and `next` letter by letter; they agree for `same` letters. If `best` has the larger letter, no start within `next … next + same` can win, so `next` jumps behind them. If `next` has the larger one, no start within `best … best + same` can win.

* Time: **O(n)** — every comparison moves one of the starts forward.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class LastSubstring {
public:
    std::string lastSubstring(const std::string& s) {
        int best = 0, next = 1, same = 0;
        while (next + same < std::ssize(s)) {
            char a = s[best + same], b = s[next + same];
            if (a == b) {
                ++same;
                continue;
            }
            if (a > b) next += same + 1;
            else {
                best = std::max(best + same + 1, next);
                next = best + 1;
            }
            same = 0;
        }
        return s.substr(best);
    }
};
""",
            trace=r"""
function run(s) {
  let i = 0, j = 1, k = 0; const V = c => A.chars('s', s, { range: [i, Math.min(i + k, s.length - 1)], hl: { ...Object.fromEntries([...Array(k).keys()].flatMap(q => [[i + q, 'sel'], [j + q, 'alt']])), [i + k]: c, [j + k]: c } }); A.step('Compare the suffix from 0 with the one from 1.', V('cur')); while (j + k < s.length) { const a = s[i + k], b = s[j + k]; if (a === b) { A.step(`Both have ${a}: compare the next letters.`, V('cur'), A.vars({ best: i, next: j, same: k + 1 })); k++; continue; } const v = V(a > b ? 'ok' : 'bad'); let t; if (a > b) { t = `${a} beats ${b}: starts ${j} to ${j + k} cannot win.`; j += k + 1; } else { t = `${b} beats ${a}: starts ${i} to ${i + k} cannot win.`; i = Math.max(i + k + 1, j); j = i + 1; } k = 0; A.step(t, v, A.vars({ best: i, next: j })); } A.step(`Last substring: "${s.slice(i)}".`, A.text('Result', s.slice(i), 'ok'));
}
A.scenario('Repeating pattern', '"cacacb"', () => run('cacacb'));
A.scenario('A word', '"leetcode"', () => run('leetcode'));
""",
        ),
    ],
)
