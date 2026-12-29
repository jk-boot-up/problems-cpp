"""3034. Number of Subarrays That Match a Pattern I"""

PROBLEM = dict(
    num=3034,
    slug='number-of-subarrays-that-match-a-pattern-i',
    title='Number of Subarrays That Match a Pattern I',
    diff='Medium',
    topic='String Matching',
    spec=r"""
`pattern[k]` is 1, 0 or -1 for "next element is larger, equal, smaller". Return how many subarrays of `nums` of length `m + 1` match the pattern of length `m`.

**Example**
```
[1,2,3,4,5,6], pattern = [1,1]       → 4
[1,4,4,1,3,5,5,3], pattern = [1,0,-1] → 2
```

**Constraints**
* `2 <= n <= 100`, `1 <= m < n`
""",
    test=r"""
static MatchPattern solution;

TEST(examples) {
    expectEqual(4, solution.countMatchingSubarrays({1, 2, 3, 4, 5, 6}, {1, 1}));
    expectEqual(2, solution.countMatchingSubarrays({1, 4, 4, 1, 3, 5, 5, 3}, {1, 0, -1}));
    expectEqual(2, solution.countMatchingSubarrays({3, 3, 2, 2}, {0}));
}
""",
    versions=[
        dict(
            name='Compare at every start',
            idea='Check the whole pattern for each start.',
            approach=r"""
**Brute force.** Stop at the first difference.

* Time: **O(n · m)** — up to `m` comparisons per start.
* Space: **O(1)**
""",
            code=r"""
class MatchPattern {
public:
    int countMatchingSubarrays(const std::vector<int>& nums, const std::vector<int>& pattern) {
        int count = 0;
        for (int i = 0; i + std::ssize(pattern) < std::ssize(nums); ++i) {
            int k = 0;
            while (k < std::ssize(pattern) &&
                   ((nums[i + k + 1] > nums[i + k]) - (nums[i + k + 1] < nums[i + k])) == pattern[k])
                ++k;
            if (k == std::ssize(pattern)) ++count;
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, p) {
  let c = 0; const C = { 1: '↑', 0: '=', '-1': '↓' }; A.step('Test the pattern at each start.', A.arr('nums', a), A.chars('pattern', p.map(x => C[x]))); for (let i = 0; i + p.length < a.length; i++) { let k = 0; while (k < p.length && Math.sign(a[i + k + 1] - a[i + k]) === p[k]) k++; const o = k === p.length; if (o) c++; A.step(o ? `Start ${i}: everything matches.` : `Start ${i}: ${a[i + k]} to ${a[i + k + 1]} is not ${C[p[k]]}.`, A.arr('nums', a, { range: [i, i + p.length], hl: o ? Object.fromEntries([...Array(p.length + 1).keys()].map(j => [i + j, 'ok'])) : { [i + k]: 'bad', [i + k + 1]: 'bad' } }), A.vars({ count: c })); } A.step(`${c} matching subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Up, equal, down', '8 numbers', () => run([1, 4, 4, 1, 3, 5, 5, 3], [1, 0, -1]));
""",
        ),
        dict(
            name='Search with the KMP algorithm',
            idea='Compare neighbours to get a sequence of -1, 0 and 1 and search the pattern in it.',
            approach=r"""
**String matching.** The signs of the differences form a "text" in which the pattern is searched. KMP precomputes for every pattern prefix the longest proper prefix that is also its suffix; after a mismatch or a hit, the search goes on from there without moving back in the text.

* Time: **O(n + m)** — the text pointer never goes back.
* Space: **O(m)** — the border table.
""",
            code=r"""
class MatchPattern {
public:
    int countMatchingSubarrays(const std::vector<int>& nums, const std::vector<int>& pattern) {
        int m = std::ssize(pattern), count = 0;
        std::vector<int> border(m);
        for (int i = 1, k = 0; i < m; ++i) {
            while (k > 0 && pattern[i] != pattern[k]) k = border[k - 1];
            if (pattern[i] == pattern[k]) ++k;
            border[i] = k;
        }
        for (int i = 1, k = 0; i < std::ssize(nums); ++i) {
            int sign = (nums[i] > nums[i - 1]) - (nums[i] < nums[i - 1]);
            while (k > 0 && (k == m || sign != pattern[k])) k = border[k - 1];
            if (sign == pattern[k]) ++k;
            if (k == m) ++count;
        }
        return count;
    }
};
""",
            trace=r"""
function run(a, p) {
  const m = p.length, B = [0], S = a.slice(1).map((x, i) => Math.sign(x - a[i])), C = { 1: '↑', 0: '=', '-1': '↓' }, T = S.map(x => C[x]), P = p.map(x => C[x]); for (let i = 1, k = 0; i < m; i++) { while (k && p[i] !== p[k]) k = B[k - 1]; if (p[i] === p[k]) k++; B[i] = k; } A.step('Translate the numbers into signs between neighbours.', A.arr('nums', a), A.chars('signs', T), A.chars('pattern', P)); A.step('Border table: how much of the pattern can be kept after a mismatch.', A.chars('pattern', P), A.arr('border', B)); let k = 0, c = 0; S.forEach((s, i) => { const o = k; while (k && (k === m || s !== p[k])) k = B[k - 1]; const f = o !== k; if (s === p[k]) k++; if (k === m) c++; A.step(`Sign ${T[i]}: ${f ? `fall back from ${o} matched signs, ` : ''}${k === m ? 'the whole pattern matches' : `${k} sign${k === 1 ? '' : 's'} matched`}.`, A.chars('signs', T, { range: [i - k + 1, i], hl: { [i]: k === m ? 'ok' : k ? 'cur' : 'bad' } }), A.chars('pattern', P, { hl: Object.fromEntries([...Array(k).keys()].map(j => [j, 'ok'])) }), A.vars({ count: c })); }); A.step(`${c} matching subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Overlapping matches', '[1,2,3,4,5,6]', () => run([1, 2, 3, 4, 5, 6], [1, 1]));
A.scenario('Up, equal, down', '8 numbers', () => run([1, 4, 4, 1, 3, 5, 5, 3], [1, 0, -1]));
""",
        ),
    ],
)
