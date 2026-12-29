"""1876. Substrings of Size Three with Distinct Characters"""

PROBLEM = dict(
    num=1876,
    slug='substrings-of-size-three-with-distinct-characters',
    title='Substrings of Size Three with Distinct Characters',
    diff='Easy',
    topic='Sliding Window',
    spec=r"""
Return how many substrings of length three have no repeated letter; equal substrings at different places count separately.

**Example**
```
"xyzzaz"    → 1
"aababcabc" → 4
```

**Constraints**
* `1 <= s.length <= 100`
""",
    test=r"""
static GoodSubstringsOfThree solution;

TEST(examples) {
    expectEqual(1, solution.countGoodSubstrings("xyzzaz"));
    expectEqual(4, solution.countGoodSubstrings("aababcabc"));
    expectEqual(0, solution.countGoodSubstrings("ab"));
}
""",
    versions=[
        dict(
            name='Window with letter counts',
            idea='Keep the counts of the window and the number of different letters.',
            approach=r"""
**General form.** This works for any window length: add the new letter, drop the old one, and compare the number of different letters with the length.

* Time: **O(n)** — each letter enters and leaves once.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class GoodSubstringsOfThree {
public:
    int countGoodSubstrings(const std::string& s) {
        int size = 3, different = 0, good = 0;
        std::vector<int> count(26);
        for (int i = 0; i < std::ssize(s); ++i) {
            if (count[s[i] - 'a']++ == 0) ++different;
            if (i >= size && --count[s[i - size] - 'a'] == 0) --different;
            if (different == size) ++good;
        }
        return good;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const c = {}; let g = 0; A.step('Count the letters inside the window.', A.chars('s', s)); [...s].forEach((x, i) => { c[x] = (c[x] || 0) + 1; if (i >= 3 && !--c[s[i - 3]]) delete c[s[i - 3]]; const d = Object.keys(c).length; if (d === 3) g++; A.step(`Add ${x}${i >= 3 ? `, drop ${s[i - 3]}` : ''}: ${d} different letter${d > 1 ? 's' : ''}.`, A.chars('s', s, { range: [Math.max(0, i - 2), i], hl: { [i]: d === 3 ? 'ok' : 'cur' } }), A.map('count', c), A.vars({ good: g })); }); A.step(`${g} good substrings.`, A.text('Result', g, 'ok'));
}
A.scenario('One good group', '"xyzzaz"', () => run('xyzzaz'));
""",
        ),
        dict(
            name='Compare three letters',
            idea='Look at each group of three neighbouring letters and test whether all differ.',
            approach=r"""
**Fixed window.** With only three letters, three comparisons are enough.

* Time: **O(n)** — three comparisons per position.
* Space: **O(1)**
""",
            code=r"""
class GoodSubstringsOfThree {
public:
    int countGoodSubstrings(const std::string& s) {
        int good = 0;
        for (int i = 2; i < std::ssize(s); ++i) {
            char a = s[i - 2], b = s[i - 1], c = s[i];
            if (a != b && b != c && a != c) ++good;
        }
        return good;
    }
};
""",
            trace=r"""
function run(s) {
  let g = 0; A.step('Slide a window of three letters.', A.chars('s', s)); for (let i = 0; i + 3 <= s.length; i++) { const w = s.slice(i, i + 3), ok = new Set(w).size === 3; if (ok) g++; A.step(`"${w}": ${ok ? 'all different' : 'a letter repeats'}.`, A.chars('s', s, { hl: Object.fromEntries([0, 1, 2].map(k => [i + k, ok ? 'ok' : 'bad'])) }), A.vars({ good: g })); } A.step(`${g} good substrings.`, A.text('Result', g, 'ok'));
}
A.scenario('One good group', '"xyzzaz"', () => run('xyzzaz'));
A.scenario('Several good groups', '"aababcabc"', () => run('aababcabc'));
""",
        ),
    ],
)
