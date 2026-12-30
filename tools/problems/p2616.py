"""2616. Minimize the Maximum Difference of Pairs"""

PROBLEM = dict(
    num=2616,
    slug='minimize-the-maximum-difference-of-pairs',
    title='Minimize the Maximum Difference of Pairs',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Form `p` pairs of indices, no index twice, so that the largest difference `|nums[i] - nums[j]|` of a pair is as small as possible. Return it (0 for `p = 0`).

**Example**
```
[10,1,2,7,1,3], p = 2 → 1
[4,2,1,2], p = 1      → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= p <= n / 2`
""",
    test=r"""
static MinimizeMaxPairDifference solution;

TEST(examples) {
    expectEqual(1, solution.minimizeMax({10, 1, 2, 7, 1, 3}, 2));
    expectEqual(0, solution.minimizeMax({4, 2, 1, 2}, 1));
    expectEqual(0, solution.minimizeMax({1, 5}, 0));
    expectEqual(3, solution.minimizeMax({10, 1, 2, 7, 1, 3}, 3));
}
""",
    versions=[
        dict(
            name='DP over pairs',
            idea='For each prefix and number of pairs, compute the smallest possible maximum.',
            approach=r"""
**Pair or skip.** With the first `i` sorted numbers, either the last one stays alone, or it is paired with its neighbour: `max(difference, best with two fewer numbers and one pair fewer)`.

* Time: **O(n · p)** — each prefix and number of pairs.
* Space: **O(p)** — three rows.
""",
            code=r"""
class MinimizeMaxPairDifference {
public:
    int minimizeMax(std::vector<int> nums, int p) {
        std::sort(nums.begin(), nums.end());
        int none = INT_MAX;
        std::vector<int> before(p + 1);
        std::vector<int> last(p + 1);
        std::fill(before.begin() + 1, before.begin() + p + 1, none);
        std::fill(last.begin() + 1, last.begin() + p + 1, none);
        for (int i = 1; i < std::ssize(nums); ++i) {
            std::vector<int> now(p + 1);
            for (int j = 1; j <= p; ++j) now[j] = std::min(last[j], std::max(nums[i] - nums[i - 1], before[j - 1]));
            before = last;
            last = std::move(now);
        }
        return last[p];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, p) {
  a = a.slice().sort((x, y) => x - y); const S = r => r.map(x => (x === Infinity ? '–' : x)); let b = [0, ...new Array(p).fill(Infinity)], l = b.slice(); A.step('Column j: smallest maximum with j pairs.', A.arr('nums', a), A.arr('best', S(l))); for (let i = 1; i < a.length; i++) { const n = [0]; for (let j = 1; j <= p; j++) n[j] = Math.min(l[j], Math.max(a[i] - a[i - 1], b[j - 1])); const h = Object.fromEntries(n.map((x, j) => [j, x !== l[j] ? 'ok' : ''])); A.step(`Pair ${a[i - 1]} and ${a[i]} (difference ${a[i] - a[i - 1]}), or leave ${a[i]} alone.`, A.arr('nums', a, { hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.arr('best', S(n), { hl: h })); b = l; l = n; } A.step(`Smallest possible maximum: ${l[p]}.`, A.text('Result', l[p], 'ok'));
}
A.scenario('Two pairs', 'p = 2', () => run([10, 1, 2, 7, 1, 3], 2));
""",
        ),
        dict(
            name='Search the difference, pair greedily',
            idea='For a limit, pairing sorted neighbours from left to right gives the most pairs.',
            approach=r"""
**Binary search on the answer.** After sorting, good partners are neighbours. For a limit, go from left to right: if two neighbours differ by at most the limit, pair them and skip both, otherwise skip one. This greedy choice gives the largest number of pairs, and more limit never means fewer pairs.

* Time: **O(n log n + n log V)** — `V` is the range of values.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MinimizeMaxPairDifference {
public:
    int minimizeMax(std::vector<int> nums, int p) {
        std::sort(nums.begin(), nums.end());
        int lo = 0, hi = nums.back() - nums[0];
        while (lo < hi) {
            int limit = std::midpoint(lo, hi), pairs = 0;
            for (int i = 1; i < std::ssize(nums); ++i) {
                if (nums[i] - nums[i - 1] > limit) continue;
                ++pairs;
                ++i;
            }
            if (pairs >= p) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(a, p) {
  a = a.slice().sort((x, y) => x - y); let l = 0, h = a.at(-1) - a[0]; A.step('Sort the numbers.', A.arr('nums', a), A.vars({ low: l, high: h })); while (l < h) { const m = (l + h) >> 1, hl = {}; let c = 0; for (let i = 1; i < a.length; i++) if (a[i] - a[i - 1] <= m) { hl[i] = hl[i - 1] = c % 2 ? 'alt' : 'ok'; c++; i++; } A.step(`Limit ${m}: ${c} pair${c === 1 ? '' : 's'}. ${c >= p ? 'Enough: try smaller.' : 'Too few: go larger.'}`, A.arr('nums', a, { hl }), A.vars({ low: l, high: h })); if (c >= p) h = m; else l = m + 1; } A.step(`Smallest possible maximum: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Two pairs', 'p = 2', () => run([10, 1, 2, 7, 1, 3], 2));
A.scenario('Everybody paired', 'p = 3', () => run([10, 1, 2, 7, 1, 3], 3));
""",
        ),
    ],
)
