"""532. K-diff Pairs in an Array"""

PROBLEM = dict(
    num=532,
    slug='k-diff-pairs-in-an-array',
    title='K-diff Pairs in an Array',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Return how many different pairs of values `(a, b)` with `|a - b| = k` can be formed from two different positions.

**Example**
```
[3,1,4,1,5], k = 2 → 2   ((1,3), (3,5))
[1,2,3,4,5], k = 1 → 4
[1,3,1,5,4], k = 0 → 1   ((1,1))
```

**Constraints**
* `1 <= nums.length <= 10^4`, `0 <= k <= 10^7`
""",
    test=r"""
static KDiffPairs solution;

TEST(examples) {
    expectEqual(2, solution.findPairs({3, 1, 4, 1, 5}, 2));
    expectEqual(4, solution.findPairs({1, 2, 3, 4, 5}, 1));
    expectEqual(1, solution.findPairs({1, 3, 1, 5, 4}, 0));
    expectEqual(2, solution.findPairs({-1, -3, 1, 1}, 2));
}
""",
    versions=[
        dict(
            name='Sort and two pointers',
            idea='In the sorted array, move whichever pointer brings the difference closer to k.',
            approach=r"""
**Two pointers in the same direction.** If the difference is too small, move the right pointer; if it is too large, the left one. After a hit, skip all copies of the left value so that the pair is not counted again.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class KDiffPairs {
public:
    int findPairs(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int pairs = 0;
        for (int l = 0, r = 1; r < std::ssize(a);) {
            if (l == r || a[r] - a[l] < k) ++r;
            else if (a[r] - a[l] > k) ++l;
            else {
                ++pairs;
                do ++l;
                while (l < std::ssize(a) && a[l] == a[l - 1]);
                r = std::max(r, l);
            }
        }
        return pairs;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let p = 0, l = 0, r = 1; A.step('Sort the numbers.', A.arr('sorted', a)); const V = c => [A.arr('sorted', a, { hl: { [l]: c, [r]: c } }), A.vars({ pairs: p })]; while (r < a.length) { if (l === r) { r++; continue; } const d = a[r] - a[l]; if (d < k) { A.step(`${a[r]} − ${a[l]} = ${d}: too small, move the right pointer.`, V('cur')); r++; } else if (d > k) { A.step(`${a[r]} − ${a[l]} = ${d}: too large, move the left pointer.`, V('alt')); l++; } else { p++; A.step(`${a[r]} − ${a[l]} = ${d}: a pair.`, V('ok')); do l++; while (l < a.length && a[l] === a[l - 1]); r = Math.max(r, l); } } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Difference two', 'k = 2', () => run([3, 1, 4, 1, 5], 2));
A.scenario('Equal values', 'k = 0', () => run([1, 3, 1, 5, 4], 0));
""",
        ),
        dict(
            name='Look up the partner',
            idea='Go through the different values once and look for value + k.',
            approach=r"""
**Count, then ask.** The map holds each value once, so every pair is found once, from its smaller value. For `k = 0`, a value needs to occur at least twice.

* Time: **O(n)** — one pass for counting, one over the values.
* Space: **O(n)** — the map.
""",
            code=r"""
class KDiffPairs {
public:
    int findPairs(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        int pairs = 0;
        for (int x : count.keys())
            if (k == 0 ? count.at(x) > 1 : count.contains(x + k)) ++pairs;
        return pairs;
    }
};
""",
            trace=r"""
function run(a, k) {
  const C = {}; a.forEach(x => (C[x] = (C[x] || 0) + 1)); let p = 0; A.step('Count the values.', A.arr('nums', a), A.map('count', C)); for (const x of Object.keys(C).map(Number)) { const o = k ? x + k in C : C[x] > 1; if (o) p++; A.step(k ? `${x}: ${x + k} ${o ? 'exists' : 'does not exist'}.` : `${x} occurs ${C[x]} time${C[x] > 1 ? 's' : ''}.`, A.map('count', C, { hl: x }), A.arr('nums', a, { hl: Object.fromEntries(a.map((y, i) => [i, y === x ? 'cur' : k && y === x + k ? 'ok' : ''])) }), A.vars({ pairs: p })); } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Difference two', 'k = 2', () => run([3, 1, 4, 1, 5], 2));
A.scenario('Equal values', 'k = 0', () => run([1, 3, 1, 5, 4], 0));
""",
        ),
    ],
)
