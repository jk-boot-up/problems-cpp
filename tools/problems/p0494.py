"""494. Target Sum"""

PROBLEM = dict(
    num=494,
    slug='target-sum',
    title='Target Sum',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Put `+` or `-` in front of every number of `nums` so the expression evaluates to `target`. Return the number of ways.

**Example**
```
nums = [1,1,1,1,1], target = 3 → 5
nums = [1], target = 1          → 1
```

**Constraints**
* `1 <= nums.length <= 20`; `0 <= nums[i] <= 1000`; `-1000 <= target <= 1000`
""",
    test=r"""
static TargetSum solution;

TEST(examples) {
    expectEqual(5, solution.findTargetSumWays({1, 1, 1, 1, 1}, 3));
    expectEqual(1, solution.findTargetSumWays({1}, 1));
}

TEST(zeros) {
    expectEqual(4, solution.findTargetSumWays({0, 0, 1}, 1));
    expectEqual(0, solution.findTargetSumWays({1}, 2));
}
""",
    versions=[
        dict(
            name='Try both signs',
            idea='Put a plus or a minus before every number.',
            approach=r"""
**Brute force.** After the last number, compare the sum with the target. Different signs often lead to the same partial sum, but each way is followed separately.

* Time: **O(2ⁿ)** — two choices per number.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class TargetSum {
public:
    int findTargetSumWays(const std::vector<int>& nums, int target) { return count(nums, 0, target); }

private:
    int count(const std::vector<int>& nums, int i, int left) {
        if (i == std::ssize(nums)) return left == 0 ? 1 : 0;
        return count(nums, i + 1, left - nums[i]) + count(nums, i + 1, left + nums[i]);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, t) {
  let c = 0, k = 0; A.step(`Reach ${t} with a sign before each number.`, A.arr('nums', a)); for (let m = 0; m < 2 ** a.length; m++) { const S = a.map((_, i) => ((m >> (a.length - 1 - i)) & 1 ? -1 : 1)), s = a.reduce((x, y, i) => x + y * S[i], 0), o = s === t; k++; if (o) c++; A.step(`${a.map((x, i) => (S[i] > 0 ? '+' : '-') + x).join(' ')} = ${s}${o ? ', a hit' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(S.map((x, i) => [i, x > 0 ? 'ok' : 'bad'])) }), A.vars({ hits: c, tested: k })); } A.step(`${c} way${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Four ones', 'target 2', () => run([1, 1, 1, 1], 2));
A.scenario('Zeros count twice', '[0,0,1], target 1', () => run([0, 0, 1], 1));
""",
        ),
        dict(
            name='Map of reachable sums',
            idea='Store for each sum in how many ways it can be reached.',
            approach=r"""
**DP forward.** Each number moves every sum up and down. Equal sums are joined and their numbers of ways added. This follows the task directly, without the transformation to a subset sum.

* Time: **O(n · S)** — up to `2S + 1` different sums per number, `S` is the total.
* Space: **O(S)** — the map.
""",
            code=r"""
class TargetSum {
public:
    int findTargetSumWays(const std::vector<int>& nums, int target) {
        MyHashMap<int, int> ways;
        ways[0] = 1;
        for (int x : nums) {
            MyHashMap<int, int> next;
            for (int sum : ways.keys()) {
                next[sum + x] += ways.at(sum);
                next[sum - x] += ways.at(sum);
            }
            ways = next;
        }
        return ways.getOrDefault(target, 0);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, t) {
  let W = new Map([[0, 1]]); const M = (k) => A.map('sum: ways', Object.fromEntries([...W].sort((x, y) => x[0] - y[0]).map(([k, v]) => [`${k} `, v])), k === undefined ? {} : { hl: `${k} ` }); A.step('Nothing used: the sum 0 in one way.', A.arr('nums', a), M()); a.forEach((x, i) => { const N = new Map(); for (const [s, w] of W) for (const y of [s + x, s - x]) N.set(y, (N.get(y) || 0) + w); W = N; A.step(`Add and subtract ${x}: ${W.size} different sums.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), M()); }); const r = W.get(t) || 0; A.step(`Look up ${t}.`, M(t)); A.step(`${r} way${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five ones', 'target 3', () => run([1, 1, 1, 1, 1], 3));
A.scenario('Different numbers', '[1,2,3,4], target 2', () => run([1, 2, 3, 4], 2));
""",
        ),
        dict(
            name='Subset-count DP',
            idea='Choosing a plus-set P: sum(P) = (total + target) / 2, so count subsets with that sum.',
            approach=r"""
**Reduce to subset counting.** With `P` the numbers given `+`: `sum(P) - (total - sum(P)) = target`, so `sum(P) = (total + target) / 2`.
If that is negative or not an integer, there are 0 ways. Otherwise `ways[s] += ways[s - x]` for each `x`, iterating `s` downward.

* Time: **O(n · S)** — S = (total + target) / 2.
* Space: **O(S)** — one array.
""",
            code=r"""
class TargetSum {
public:
    int findTargetSumWays(const std::vector<int>& nums, int target) {
        int total = 0;
        for (int x : nums) total += x;
        if (std::abs(target) > total || (total + target) % 2 != 0) return 0;
        int goal = (total + target) / 2;
        std::vector<int> ways(goal + 1);
        ways[0] = 1;
        for (int x : nums) {
            for (int s = goal; s >= x; --s) ways[s] += ways[s - x];
        }
        return ways[goal];
    }
};
""",
            trace=r"""
function run(nums, target) {
  const total = nums.reduce((s, x) => s + x, 0), goal = (total + target) / 2;
  A.step(`Let P be the numbers given a plus sign. Then sum(P) − (${total} − sum(P)) = ${target}, so sum(P) = (${total} + ${target}) / 2 = ${goal}.`, A.arr('nums', nums));
  const ways = [1, ...new Array(goal).fill(0)];
  nums.forEach((x, i) => { for (let s = goal; s >= x; s--) ways[s] += ways[s - x]; A.step(`Include ${x}: ways[s] += ways[s − ${x}].`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.arr('ways (subsets per sum)', ways, { hl: { [goal]: 'alt' } })); });
  A.step(`${ways[goal]} subsets sum to ${goal}, so ${ways[goal]} sign assignments reach ${target}.`, A.text('Result', ways[goal], 'ok'));
}
A.scenario('Five ones', 'nums = [1,1,1,1,1], target = 3', () => run([1, 1, 1, 1, 1], 3));
""",
        ),
    ],
)
