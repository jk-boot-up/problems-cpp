"""1658. Minimum Operations to Reduce X to Zero"""

PROBLEM = dict(
    num=1658,
    slug='minimum-operations-to-reduce-x-to-zero',
    title='Minimum Operations to Reduce X to Zero',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
In one operation, remove the leftmost or rightmost element of `nums` and subtract it from `x`. Return the minimum number of operations to
make `x` exactly 0, or `-1`.

**Example**
```
nums = [1,1,4,2,3],    x = 5  → 2   (remove 3 and 2)
nums = [5,6,7,8,9],    x = 4  → -1
nums = [3,2,20,1,1,3], x = 10 → 5
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^4`, `1 <= x <= 10^9`
""",
    test=r"""
static MinOperationsReduceX solution;

TEST(examples) {
    expectEqual(2, solution.minOperations({1, 1, 4, 2, 3}, 5));
    expectEqual(-1, solution.minOperations({5, 6, 7, 8, 9}, 4));
    expectEqual(5, solution.minOperations({3, 2, 20, 1, 1, 3}, 10));
    expectEqual(-1, solution.minOperations({1, 1}, 3));
    expectEqual(1, solution.minOperations({5}, 5));
    expectEqual(3, solution.minOperations({1, 2, 3}, 6));
}
""",
    versions=[
        dict(
            name='Look up the matching start',
            idea='Store all sums from the left and combine them with sums from the right.',
            approach=r"""
**Hash map.** `left` maps the sum of the first `i` numbers to `i`. Then take numbers from the right one after the other and look up the missing rest. Both parts may not overlap, so together they contain at most `n` numbers.

* Time: **O(n)** — two passes with one map access per step.
* Space: **O(n)** — the sums.
""",
            code=r"""
class MinOperationsReduceX {
public:
    int minOperations(const std::vector<int>& nums, int x) {
        int n = std::ssize(nums), sum = 0, best = n + 1;
        MyHashMap<int, int> left;
        left[0] = 0;
        for (int i = 0; i < n; ++i) left[sum += nums[i]] = i + 1;
        sum = 0;
        for (int taken = 0; taken <= n; ++taken) {
            std::optional<int> front = left.get(x - sum);
            if (front.has_value() && (*front) + taken <= n) best = std::min(best, (*front) + taken);
            if (taken < n) sum += nums[n - 1 - taken];
        }
        return best > n ? -1 : best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, x) {
  const n = a.length, L = new Map([[0, 0]]); let s = 0, b = n + 1; a.forEach((v, i) => L.set((s += v), i + 1)); A.step('Sums of the first numbers and how many they need.', A.arr('nums', a), A.hashTable('left', L)); s = 0; for (let t = 0; t <= n; t++) { const f = L.get(x - s), o = f !== undefined && f + t <= n; if (o) b = Math.min(b, f + t); const H = {}; for (let k = n - t; k < n; k++) H[k] = 'sel'; if (o) for (let k = 0; k < f; k++) H[k] = 'ok'; A.step(`${t} from the right: ${s}. ${x - s < 0 ? 'This is too much' : o ? `The rest ${x - s} needs ${f} from the left` : f !== undefined ? `The rest ${x - s} would overlap` : `No start has the sum ${x - s}`}.`, A.arr('nums', a, { hl: H }), A.hashTable('left', L, o ? { hl: x - s } : {}), A.vars({ best: b > n ? '–' : b })); if (x - s < 0) break; if (t < n) s += a[n - 1 - t]; } const r = b > n ? -1 : b; A.step(r < 0 ? 'Not possible.' : `${r} operation${r === 1 ? '' : 's'}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Both ends', '[3,2,20,1,1,3], x = 10', () => run([3, 2, 20, 1, 1, 3], 10));
A.scenario('Impossible', '[5,6,7,8,9], x = 4', () => run([5, 6, 7, 8, 9], 4));
""",
        ),
        dict(
            name='Longest middle window',
            idea='Removing from both ends leaves a middle block summing to total − x; find the longest such block.',
            approach=r"""
**Flip the view.** Whatever is removed is a prefix plus a suffix; what is left is a contiguous block with sum `total - x`. Fewest removals
means the **longest** such block. All values are positive, so a sliding window finds it: grow the right end, shrink from the left while the
sum is too big, and record the length when the sum is exactly right.

* Time: **O(n)** — both ends of the window only move to the right.
* Space: **O(1)**.
""",
            code=r"""
class MinOperationsReduceX {
public:
    int minOperations(const std::vector<int>& nums, int x) {
        long long total = 0;
        for (int v : nums) total += v;
        long long need = total - x;
        if (need < 0) return -1;
        int best = -1, lo = 0;
        long long sum = 0;
        for (int hi = 0; hi < std::ssize(nums); ++hi) {
            sum += nums[hi];
            while (sum > need) sum -= nums[lo++];
            if (sum == need) best = std::max(best, hi - lo + 1);
        }
        if (need == 0) best = std::max(best, 0);
        return best < 0 ? -1 : static_cast<int>(nums.size()) - best;
    }
};
""",
            trace=r"""
function run(nums, x) {
  const total = nums.reduce((a, b) => a + b, 0), need = total - x; let lo = 0, sum = 0, best = -1;
  A.step(`Removing from the ends leaves a middle block. It must sum to ${total} − ${x} = ${need}; make it as long as possible.`, A.arr('nums', nums), A.vars({ total, need }));
  for (let hi = 0; hi < nums.length; hi++) {
    sum += nums[hi]; let shrunk = 0;
    while (sum > need && lo <= hi) { sum -= nums[lo++]; shrunk++; }
    const hit = sum === need; if (hit) best = Math.max(best, hi - lo + 1);
    A.step(`Add ${nums[hi]}${shrunk ? `, drop ${shrunk} from the left` : ''}. Window sum ${sum}${hit ? ` = ${need}: keep ${hi - lo + 1}, remove ${nums.length - (hi - lo + 1)}` : ''}.`, A.arr('nums', nums, { range: [lo, hi], hl: hit ? Object.fromEntries(nums.map((_, i) => [i, i < lo || i > hi ? 'bad' : 'ok'])) : {} }), A.vars({ sum, longest: best }));
  }
  const ans = best < 0 ? -1 : nums.length - best;
  A.step(best < 0 ? 'No block has the right sum.' : `Longest block ${best}, so ${ans} removals.`, A.text('Result', ans, best < 0 ? 'bad' : 'ok'));
}
A.scenario('Both ends', '[3,2,20,1,1,3], x = 10', () => run([3, 2, 20, 1, 1, 3], 10));
A.scenario('Example', '[1,1,4,2,3], x = 5', () => run([1, 1, 4, 2, 3], 5));
""",
        ),
    ],
)
