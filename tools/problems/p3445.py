"""3445. Maximum Difference Between Even and Odd Frequency II"""

PROBLEM = dict(
    num=3445,
    slug='maximum-difference-between-even-and-odd-frequency-ii',
    title='Maximum Difference Between Even and Odd Frequency II',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
`s` consists of the digits 0 to 4. In a substring of length at least `k`, let `a` be a character with an odd frequency and `b` one with an even frequency greater than 0. Return the largest `freq[a] - freq[b]`.

**Example**
```
"12233", k = 4   → -1
"1122211", k = 3 → 1
"110", k = 3     → -1
```

**Constraints**
* up to `3 * 10^4` characters
""",
    test=r"""
static FrequencyDifference solution;

TEST(examples) {
    expectEqual(-1, solution.maxDifference("12233", 4));
    expectEqual(1, solution.maxDifference("1122211", 3));
    expectEqual(-1, solution.maxDifference("110", 3));
    expectEqual(1, solution.maxDifference("0012031220143", 5));
}
""",
    versions=[
        dict(
            name='Count every substring',
            idea='Extend from each start and look at the five counts.',
            approach=r"""
**Brute force.** In a fixed substring, the best choice is the largest odd count and the smallest even count above 0.

* Time: **O(5 · n²)** — five counts for each substring.
* Space: **O(1)** — five counters.
""",
            code=r"""
class FrequencyDifference {
public:
    int maxDifference(const std::string& s, int k) {
        int best = INT_MIN;
        for (int i = 0; i < std::ssize(s); ++i) {
            std::vector<int> count(5);
            for (int j = i; j < std::ssize(s); ++j) {
                ++count[s[j] - '0'];
                if (j - i + 1 < k) continue;
                int odd = 0, even = INT_MAX;
                for (int c : count) {
                    if (c % 2 == 1) odd = std::max(odd, c);
                    else if (c > 0) even = std::min(even, c);
                }
                if (odd > 0 && even < INT_MAX) best = std::max(best, odd - even);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, k) {
  let b = -Infinity; const f = x => (Number.isFinite(x) ? x : '–'); A.step(`All substrings of length at least ${k}.`, A.chars('s', s)); for (let i = 0; i < s.length; i++) { const C = {}; for (let j = i; j < s.length; j++) { C[s[j]] = (C[s[j]] || 0) + 1; if (j - i + 1 < k) continue; const V = Object.values(C), o = Math.max(...V.filter(x => x % 2), -Infinity), e = Math.min(...V.filter(x => x % 2 === 0), Infinity), g = Number.isFinite(o) && Number.isFinite(e); if (g) b = Math.max(b, o - e); A.step(g ? `${s.slice(i, j + 1)}: ${o} − ${e} = ${o - e}.` : `${s.slice(i, j + 1)}: no ${Number.isFinite(o) ? 'even' : 'odd'} frequency.`, A.chars('s', s, { range: [i, j] }), A.map('frequency', C), A.vars({ best: f(b) })); } } A.step(`Largest difference ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two characters', 'k = 3', () => run('1122211', 3));
A.scenario('Three characters', 'k = 4', () => run('12233', 4));
""",
        ),
        dict(
            name='Best prefix per parity',
            idea='Fix the two characters, then combine each end with the best earlier start of the right parity.',
            approach=r"""
**Prefix differences.** There are only 20 pairs `(a, b)`. For a pair, let `d` be the count of `a` minus the count of `b` in a prefix. The value of a substring is `d(end) - d(start)`, so the smallest `d(start)` is best. The parity of both counts decides which starts fit: `a` must change its parity, `b` must not. Therefore keep one minimum for each of the four parity combinations. A start is released only when the substring is long enough and contains `b`; the left pointer only moves forward.

* Time: **O(20 · n)** — one pass with two pointers per pair.
* Space: **O(1)** — four minima.
""",
            code=r"""
class FrequencyDifference {
public:
    int maxDifference(const std::string& s, int k) {
        int best = INT_MIN;
        for (char a = '0'; a <= '4'; ++a)
            for (char b = '0'; b <= '4'; ++b)
                if (a != b) best = std::max(best, difference(s, k, a, b));
        return best;
    }

private:
    int difference(const std::string& s, int k, char a, char b) {
        int none = INT_MAX / 2, best = INT_MIN;
        std::vector<int> min = {none, none, none, none};
        int endA = 0, endB = 0, startA = 0, startB = 0;
        for (int end = 1, start = 0; end <= std::ssize(s); ++end) {
            if (s[end - 1] == a) ++endA;
            if (s[end - 1] == b) ++endB;
            while (end - start >= k && endB > startB) {
                int parity = startA % 2 * 2 + startB % 2;
                min[parity] = std::min(min[parity], startA - startB);
                if (s[start] == a) ++startA;
                if (s[start] == b) ++startB;
                ++start;
            }
            int fitting = min[(endA + 1) % 2 * 2 + endB % 2];
            if (fitting != none) best = std::max(best, endA - endB - fitting);
        }
        return best;
    }
};
""",
            trace=r"""
function run(s, k) {
  const U = [...new Set(s)].sort(), N = ['even, even', 'even, odd', 'odd, even', 'odd, odd']; let B = -Infinity; const f = x => (Number.isFinite(x) ? x : '–'); A.step(`Substrings of length at least ${k}. Test each pair of characters.`, A.chars('s', s)); for (const a of U) for (const b of U) { if (a === b) continue; const M = [Infinity, Infinity, Infinity, Infinity]; let A1 = 0, B1 = 0, A0 = 0, B0 = 0, st = 0; for (let e = 1; e <= s.length; e++) { if (s[e - 1] === a) A1++; if (s[e - 1] === b) B1++; const o = st; while (e - st >= k && B1 > B0) { const p = A0 % 2 * 2 + B0 % 2; M[p] = Math.min(M[p], A0 - B0); if (s[st] === a) A0++; if (s[st] === b) B0++; st++; } const q = (A1 + 1) % 2 * 2 + B1 % 2, v = A1 - B1 - M[q]; if (M[q] < Infinity) B = Math.max(B, v); if (e < k) continue; A.step(`a = ${a}, b = ${b}, end ${e - 1}: ${st > o ? `${st - o} new start${st - o > 1 ? 's' : ''}, ` : ''}${M[q] < Infinity ? `${A1 - B1} − ${M[q] < 0 ? `(${M[q]})` : M[q]} = ${v}` : 'no fitting start'}.`, A.chars('s', s, { hl: Object.fromEntries([...s].slice(0, e).map((c, i) => [i, c === a ? 'ok' : c === b ? 'alt' : ''])) }), A.map('smallest start by parity of a and b', Object.fromEntries(N.map((n, i) => [n, f(M[i])])), { hl: N[q] }), A.vars({ best: f(B) })); } } A.step(`Largest difference ${B}.`, A.text('Result', B, 'ok'));
}
A.scenario('Two characters', 'k = 3', () => run('1122211', 3));
A.scenario('Three characters', 'k = 4', () => run('12233', 4));
""",
        ),
    ],
)
