"""3234. Count the Number of Substrings With Dominant Ones"""

PROBLEM = dict(
    num=3234,
    slug='count-the-number-of-substrings-with-dominant-ones',
    title='Count the Number of Substrings With Dominant Ones',
    diff='Medium',
    topic='Enumeration',
    spec=r"""
A binary string has dominant ones if its number of ones is at least the square of its number of zeros. Return how many substrings have dominant ones.

**Example**
```
"00011"  → 5
"101101" → 16
```

**Constraints**
* `1 <= s.length <= 4 * 10^4`
""",
    test=r"""
static DominantOnes solution;

TEST(examples) {
    expectEqual(5, solution.numberOfSubstrings("00011"));
    expectEqual(16, solution.numberOfSubstrings("101101"));
    expectEqual(0, solution.numberOfSubstrings("0"));
    expectEqual(10, solution.numberOfSubstrings("1111"));
}
""",
    versions=[
        dict(
            name='Count every substring',
            idea='Extend from each start and keep both counts.',
            approach=r"""
**Brute force.** One more character changes only one of the two counts.

* Time: **O(n²)** — all substrings.
* Space: **O(1)**
""",
            code=r"""
class DominantOnes {
public:
    int numberOfSubstrings(const std::string& s) {
        int total = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            long long zeros = 0, ones = 0;
            for (int j = i; j < std::ssize(s); ++j) {
                if (s[j] == '0') ++zeros;
                else ++ones;
                if (ones >= zeros * zeros) ++total;
            }
        }
        return total;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  let t = 0; A.step('Extend from each start.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { let z = 0, o = 0; for (let j = i; j < s.length; j++) { if (s[j] === '0') z++; else o++; const g = o >= z * z; if (g) t++; A.step(`${s.slice(i, j + 1)}: ${o} one${o === 1 ? '' : 's'}, ${z}² = ${z * z}: ${g ? 'good' : 'not enough'}.`, A.chars('s', s, { range: [i, j], hl: { [j]: g ? 'ok' : 'bad' } }), A.vars({ total: t })); } } A.step(`${t} substrings.`, A.text('Result', t, 'ok'));
}
A.scenario('Zeros first', '"00011"', () => run('00011'));
""",
        ),
        dict(
            name='Jump from zero to zero',
            idea='A dominant substring has few zeros, so for each end only about √n groups of starts are possible.',
            approach=r"""
**Group the starts by the number of zeros.** For a fixed end, go to the left from zero to zero. All starts between two zeros have the same number of zeros, and one more 1 for each step to the left. With `z` zeros, the longest one has `ones` ones; exactly `ones - z² + 1` of these starts are good, but not more than the group has. As soon as `z²` is larger than the length, stop.

* Time: **O(n · √n)** — at most `√n` jumps per end.
* Space: **O(n)** — the previous zero of each index.
""",
            code=r"""
class DominantOnes {
public:
    int numberOfSubstrings(const std::string& s) {
        int n = std::ssize(s), total = 0;
        std::vector<int> before(n + 1);  // places from 1 on: the last zero before this place, or 0
        for (int i = 1; i <= n; ++i) before[i] = i == 1 || s[i - 2] == '0' ? i - 1 : before[i - 1];
        for (int end = 1; end <= n; ++end) {
            int zeros = s[end - 1] == '0' ? 1 : 0;
            for (int start = end; start > 0 && zeros * zeros <= n; start = before[start], ++zeros) {
                int ones = end - before[start] - zeros;
                if (ones >= zeros * zeros) total += std::min(start - before[start], ones - zeros * zeros + 1);
            }
        }
        return total;
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length; let t = 0; A.step('Fix the end and go left from zero to zero.', A.chars('s', s)); for (let e = 0; e < n; e++) { let z = s[e] === '0' ? 1 : 0; for (let p = e; p >= 0 && z * z <= n; z++) { let b = p - 1; while (b >= 0 && s[b] === '1') b--; const o = e - b - z, c = o >= z * z ? Math.min(p - b, o - z * z + 1) : 0; t += c; A.step(`End ${e}, starts ${b + 1} to ${p}, ${z} zero${z === 1 ? '' : 's'}, up to ${o} one${o === 1 ? '' : 's'}: ${c} good.`, A.chars('s', s, { range: [b + 1, e], hl: { ...Object.fromEntries([...Array(p - b).keys()].map(k => [b + 1 + k, k < c ? 'ok' : 'bad'])), [e]: 'cur' } }), A.vars({ total: t })); p = b; } } A.step(`${t} substrings.`, A.text('Result', t, 'ok'));
}
A.scenario('Many ones', '"101101"', () => run('101101'));
A.scenario('Zeros first', '"00011"', () => run('00011'));
""",
        ),
    ],
)
