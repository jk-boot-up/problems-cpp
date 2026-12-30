"""2560. House Robber IV"""

PROBLEM = dict(
    num=2560,
    slug='house-robber-iv',
    title='House Robber IV',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
A robber never robs two neighbouring houses and takes at least `k` houses. The capability is the largest amount taken from a single house. Return the smallest possible capability.

**Example**
```
[2,3,5,9], k = 2   → 5
[2,7,9,3,1], k = 2 → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`, `k <= (n + 1) / 2`
""",
    test=r"""
static HouseRobberFour solution;

TEST(examples) {
    expectEqual(5, solution.minCapability({2, 3, 5, 9}, 2));
    expectEqual(2, solution.minCapability({2, 7, 9, 3, 1}, 2));
    expectEqual(9, solution.minCapability({9, 9, 9}, 1));
    expectEqual(4, solution.minCapability({4, 1, 3, 1, 2}, 3));
}
""",
    versions=[
        dict(
            name='DP over houses and count',
            idea='Compute the smallest capability for every number of houses.',
            approach=r"""
**Rob or skip.** `best[j]` for the first `i` houses is the smaller of skipping house `i`, and robbing it: the larger of its amount and `best[j - 1]` two houses earlier.

* Time: **O(n · k)** — each house and count.
* Space: **O(k)** — three rows.
""",
            code=r"""
class HouseRobberFour {
public:
    int minCapability(const std::vector<int>& nums, int k) {
        int none = INT_MAX;
        std::vector<int> before(k + 1);
        std::vector<int> last(k + 1);
        std::fill(before.begin() + 1, before.begin() + k + 1, none);
        std::fill(last.begin() + 1, last.begin() + k + 1, none);
        for (int x : nums) {
            std::vector<int> now(k + 1);
            for (int j = 1; j <= k; ++j) now[j] = std::min(last[j], std::max(x, before[j - 1]));
            before = last;
            last = std::move(now);
        }
        return last[k];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  let p = [0, ...new Array(k).fill(Infinity)], l = p.slice(); const S = r => r.map(x => (x === Infinity ? '–' : x)); A.step('Column j holds the smallest capability for j houses.', A.arr('nums', a), A.arr('best', S(l))); a.forEach((x, i) => { const n = [0]; for (let j = 1; j <= k; j++) n[j] = Math.min(l[j], Math.max(x, p[j - 1])); const ch = Object.fromEntries(n.map((v, j) => [j, v !== l[j] ? 'ok' : ''])); A.step(`House ${i} with ${x}: rob it on top of the row two houses back, or skip it.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('two houses back', S(p)), A.arr('best', S(n), { hl: ch })); p = l; l = n; }); A.step(`Smallest capability: ${l[k]}.`, A.text('Result', l[k], 'ok'));
}
A.scenario('Cheap houses at the ends', '[2,7,9,3,1], k = 2', () => run([2, 7, 9, 3, 1], 2));
""",
        ),
        dict(
            name='Search the capability',
            idea='For a given limit, greedily rob every allowed house; find the smallest limit that reaches k.',
            approach=r"""
**Binary search on the answer.** With a limit `c`, take each house with `nums[i] <= c` as early as possible and skip the next one; this gives the most houses. More limit never means fewer houses, so search for the smallest `c` that allows `k`.

* Time: **O(n log V)** — `V` is the largest amount.
* Space: **O(1)**
""",
            code=r"""
class HouseRobberFour {
public:
    int minCapability(const std::vector<int>& nums, int k) {
        int lo = 1, hi = 0;
        for (int x : nums) hi = std::max(hi, x);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi), houses = 0;
            for (int i = 0; i < std::ssize(nums); ++i) {
                if (nums[i] > mid) continue;
                ++houses;
                ++i;  // skip the neighbour
            }
            if (houses >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(a, k) {
  let lo = 1, hi = Math.max(...a); A.step(`Search the smallest limit that allows ${k} houses.`, A.arr('nums', a), A.vars({ low: lo, high: hi })); while (lo < hi) { const m = (lo + hi) >> 1, hl = {}; let c = 0; for (let i = 0; i < a.length; i++) if (a[i] <= m) { hl[i] = 'ok'; c++; i++; } A.step(`Limit ${m}: ${c} house${c === 1 ? '' : 's'}. ${c >= k ? 'Enough: try less.' : 'Too few: allow more.'}`, A.arr('nums', a, { hl }), A.vars({ low: lo, high: hi })); if (c >= k) hi = m; else lo = m + 1; } A.step(`Smallest capability: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Rising amounts', '[2,3,5,9], k = 2', () => run([2, 3, 5, 9], 2));
A.scenario('Cheap houses at the ends', '[2,7,9,3,1], k = 2', () => run([2, 7, 9, 3, 1], 2));
""",
        ),
    ],
)
