"""2448. Minimum Cost to Make Array Equal"""

PROBLEM = dict(
    num=2448,
    slug='minimum-cost-to-make-array-equal',
    title='Minimum Cost to Make Array Equal',
    diff='Hard',
    topic='Greedy',
    spec=r"""
Raising or lowering `nums[i]` by 1 costs `cost[i]`. Return the smallest total cost that makes all elements equal.

**Example**
```
nums = [1,3,5,2], cost = [2,3,1,14] → 8   (all become 2)
nums = [2,2,2,2,2], cost = [4,2,8,1,3] → 0
```

**Constraints**
* `1 <= n <= 10^5`, values up to `10^6`
""",
    test=r"""
static MinCostToEqualize solution;

TEST(examples) {
    expectEqual(8LL, solution.minCost({1, 3, 5, 2}, {2, 3, 1, 14}));
    expectEqual(0LL, solution.minCost({2, 2, 2, 2, 2}, {4, 2, 8, 1, 3}));
    expectEqual(999999000000LL, solution.minCost({1, 1000000}, {1000000, 1000000}));
}
""",
    versions=[
        dict(
            name='Try every value as target',
            idea='The best target is one of the values; compute the cost for each.',
            approach=r"""
**Brute force.** Between two neighbouring values the cost changes linearly, so a minimum lies at one of the given values.

* Time: **O(n²)** — `n` targets, `n` terms each.
* Space: **O(1)**
""",
            code=r"""
class MinCostToEqualize {
public:
    long long minCost(const std::vector<int>& nums, const std::vector<int>& cost) {
        long long best = LLONG_MAX;
        for (int target : nums) {
            long long total = 0;
            for (int i = 0; i < std::ssize(nums); ++i)
                total += static_cast<long long>(std::abs(nums[i] - target)) * cost[i];
            best = std::min(best, total);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, c) {
  let b = Infinity; A.step('Try each value as the target.', A.arr('nums', a), A.arr('cost', c)); a.forEach((t, k) => { const p = a.map((x, i) => Math.abs(x - t) * c[i]), s = p.reduce((x, y) => x + y); b = Math.min(b, s); A.step(`Target ${t}: total ${s}.`, A.arr('nums', a, { hl: { [k]: 'cur' } }), A.arr('price', p), A.vars({ best: b })); }); A.step(`Smallest total: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One heavy element', '[1,3,5,2]', () => run([1, 3, 5, 2], [2, 3, 1, 14]));
""",
        ),
        dict(
            name='Binary search on the slope',
            idea='The cost falls and then rises; compare neighbouring targets to find the turning point.',
            approach=r"""
**Convex function.** If the cost at `mid` is larger than at `mid + 1`, the minimum lies further right, otherwise at `mid` or to the left.

* Time: **O(n log V)** — `V` is the range of values.
* Space: **O(1)**
""",
            code=r"""
class MinCostToEqualize {
public:
    long long minCost(const std::vector<int>& nums, const std::vector<int>& cost) {
        int lo = INT_MAX, hi = 0;
        for (int x : nums) {
            lo = std::min(lo, x);
            hi = std::max(hi, x);
        }
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (total(nums, cost, mid) > total(nums, cost, mid + 1)) lo = mid + 1;
            else hi = mid;
        }
        return total(nums, cost, lo);
    }

private:
    long long total(const std::vector<int>& nums, const std::vector<int>& cost, int target) {
        long long sum = 0;
        for (int i = 0; i < std::ssize(nums); ++i) sum += static_cast<long long>(std::abs(nums[i] - target)) * cost[i];
        return sum;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a, c) {
  const F = t => a.reduce((s, x, i) => s + Math.abs(x - t) * c[i], 0); let l = Math.min(...a), h = Math.max(...a); const L = l, X = [...Array(h - l + 1).keys()].map(i => L + i); A.step('Search the lowest point of the cost curve.', A.arr('nums', a), A.arr('cost', c)); while (l < h) { const m = (l + h) >> 1, p = F(m), q = F(m + 1); A.step(`Target ${m} costs ${p}, target ${m + 1} costs ${q}: go ${p > q ? 'right' : 'left'}.`, A.arr('targets', X, { noIdx: true, range: [l - L, h - L], hl: { [m - L]: 'cur', [m + 1 - L]: 'alt' } })); if (p > q) l = m + 1; else h = m; } A.step(`Only target ${l} is left.`, A.arr('targets', X, { noIdx: true, hl: { [l - L]: 'ok' } })); A.step(`Smallest total: ${F(l)}.`, A.text('Result', F(l), 'ok'));
}
A.scenario('Balanced costs', '[8,1,4,6,2]', () => run([8, 1, 4, 6, 2], [2, 3, 2, 3, 1]));
""",
        ),
        dict(
            name='Weighted median',
            idea='The total cost is smallest at the median when each value counts as often as its cost.',
            approach=r"""
**Weighted median.** Moving the target up by 1 costs the weights on its left and saves the weights on its right. It pays off while the left side weighs less than half. So sort by value and stop at the first one where the running weight reaches half of the total.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the order.
""",
            code=r"""
class MinCostToEqualize {
public:
    long long minCost(const std::vector<int>& nums, const std::vector<int>& cost) {
        std::vector<int> order(nums.size());
        long long weight = 0, left = 0, total = 0;
        for (int i = 0; i < std::ssize(order); ++i) {
            order[i] = i;
            weight += cost[i];
        }
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return nums[a] < nums[b]; });
        int target = 0;
        for (int i : order) {
            left += cost[i];
            if (2 * left >= weight) {
                target = nums[i];
                break;
            }
        }
        for (int i = 0; i < std::ssize(nums); ++i)
            total += static_cast<long long>(std::abs(nums[i] - target)) * cost[i];
        return total;
    }
};
""",
            trace=r"""
function run(a, c) {
  const o = a.map((_, i) => i).sort((x, y) => a[x] - a[y]), v = o.map(i => a[i]), w = o.map(i => c[i]), W = w.reduce((x, y) => x + y); A.step('Sort the values together with their costs.', A.arr('nums', v), A.arr('cost', w)); let l = 0, t = 0; for (let i = 0; i < v.length; i++) { l += w[i]; const ok = 2 * l >= W; A.step(`Weight up to ${v[i]}: ${l} of ${W}. ${ok ? 'At least half: this is the target.' : 'Less than half: go on.'}`, A.arr('nums', v, { hl: { [i]: ok ? 'ok' : 'cur' } }), A.arr('cost', w, { range: [0, i] })); if (ok) { t = v[i]; break; } } const p = v.map((x, i) => Math.abs(x - t) * w[i]), s = p.reduce((x, y) => x + y); A.step(`Move everything to ${t}.`, A.arr('nums', v), A.arr('price', p)); A.step(`Total: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('One heavy element', '[1,3,5,2]', () => run([1, 3, 5, 2], [2, 3, 1, 14]));
A.scenario('Balanced costs', '[8,1,4,6,2]', () => run([8, 1, 4, 6, 2], [2, 3, 2, 3, 1]));
""",
        ),
    ],
)
