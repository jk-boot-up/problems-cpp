"""1781. Sum of Beauty of All Substrings"""

PROBLEM = dict(
    num=1781,
    slug='sum-of-beauty-of-all-substrings',
    title='Sum of Beauty of All Substrings',
    diff='Medium',
    topic='Counting',
    spec=r"""
The beauty of a string is the count of its most frequent letter minus the count of its least frequent letter that occurs. Return the sum of the beauty of all substrings of `s`.

**Example**
```
"aabcb"   → 5
"aabcbaa" → 17
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters
""",
    test=r"""
static SubstringBeauty solution;

TEST(examples) {
    expectEqual(5, solution.beautySum("aabcb"));
    expectEqual(17, solution.beautySum("aabcbaa"));
    expectEqual(0, solution.beautySum("abc"));
}
""",
    versions=[
        dict(
            name='Count every substring again',
            idea='Cut out each substring and count its letters from the beginning.',
            approach=r"""
**Brute force.** Start and end are fixed first; a third loop counts the letters between them.

* Time: **O(n³)** — `n²` substrings with up to `n` letters.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class SubstringBeauty {
public:
    int beautySum(const std::string& s) {
        int total = 0;
        for (int i = 0; i < std::ssize(s); ++i)
            for (int j = i; j < std::ssize(s); ++j) total += beauty(s, i, j);
        return total;
    }

private:
    int beauty(const std::string& s, int from, int to) {
        std::vector<int> count(26);
        for (int i = from; i <= to; ++i) ++count[s[i] - 'a'];
        int most = 0, least = std::ssize(s);
        for (int c : count) {
            most = std::max(most, c);
            if (c > 0) least = std::min(least, c);
        }
        return most - least;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(s) {
  let t = 0, w = 0; A.step('Look at every substring by itself.', A.chars('s', s)); for (let i = 0; i < s.length; i++) for (let j = i; j < s.length; j++) { const C = {}; for (const c of s.slice(i, j + 1)) { C[c] = (C[c] || 0) + 1; w++; } const v = Object.values(C), a = Math.max(...v), b = Math.min(...v); t += a - b; A.step(`"${s.slice(i, j + 1)}": ${a} − ${b} = ${a - b}.`, A.chars('s', s, { range: [i, j] }), A.map('count', C), A.vars({ total: t, 'letters counted': w })); } A.step(`Total beauty ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Few repeated letters', '"aabcb"', () => run('aabcb'));
""",
        ),
        dict(
            name='Extend each substring',
            idea='Fix the start, add one letter at a time and keep 26 counters.',
            approach=r"""
**Reuse the counters.** Two substrings with the same start differ by one letter only, so one counter changes per step. Afterwards, look at the 26 counters for the largest and the smallest positive one.

* Time: **O(26 · n²)** — a constant amount of work for each substring.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class SubstringBeauty {
public:
    int beautySum(const std::string& s) {
        int total = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            std::vector<int> count(26);
            for (int j = i; j < std::ssize(s); ++j) {
                ++count[s[j] - 'a'];
                int most = 0, least = std::ssize(s);
                for (int c : count) {
                    most = std::max(most, c);
                    if (c > 0) least = std::min(least, c);
                }
                total += most - least;
            }
        }
        return total;
    }
};
""",
            trace=r"""
function run(s) {
  let t = 0; A.step('Fix a start and extend to the right.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { const C = {}; for (let j = i; j < s.length; j++) { C[s[j]] = (C[s[j]] || 0) + 1; const v = Object.values(C), a = Math.max(...v), b = Math.min(...v); t += a - b; if (j > i + 1) A.step(`"${s.slice(i, j + 1)}": ${a} − ${b} = ${a - b}.`, A.chars('s', s, { range: [i, j], hl: { [j]: 'cur' } }), A.map('count', C, { hl: s[j] }), A.vars({ total: t })); } } A.step(`Total beauty ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Few repeated letters', '"aabcb"', () => run('aabcb'));
A.scenario('Longer string', '"aabcbaa"', () => run('aabcbaa'));
""",
        ),
    ],
)
