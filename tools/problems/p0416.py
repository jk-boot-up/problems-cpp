"""416. Partition Equal Subset Sum"""

PROBLEM = dict(
    num=416,
    slug='partition-equal-subset-sum',
    title='Partition Equal Subset Sum',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Return `true` if `nums` can be split into two subsets with equal sums.

**Example**
```
[1,5,11,5] → true ([1,5,5] and [11]),   [1,2,3,5] → false
```

**Constraints**
* `1 <= nums.length <= 200`; `1 <= nums[i] <= 100`
""",
    test=r"""
static PartitionEqualSubsetSum solution;

TEST(examples) {
    expectTrue(solution.canPartition({1, 5, 11, 5}));
    expectFalse(solution.canPartition({1, 2, 3, 5}));
    expectFalse(solution.canPartition({1}));
}
""",
    versions=[
        dict(
            name='Take or leave',
            idea='Search a selection whose sum is half of the total.',
            approach=r"""
**Recursion.** Both parts must have half of the total, so an odd total is impossible. For each number, try with and without it.

* Time: **O(2ⁿ)** — two choices per number.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class PartitionEqualSubsetSum {
public:
    bool canPartition(const std::vector<int>& nums) {
        int total = std::accumulate(nums.begin(), nums.end(), 0);
        return total % 2 == 0 && reach(nums, 0, total / 2);
    }

private:
    bool reach(const std::vector<int>& nums, int i, int left) {
        if (left == 0) return true;
        if (left < 0 || i == std::ssize(nums)) return false;
        return reach(nums, i + 1, left - nums[i]) || reach(nums, i + 1, left);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  const T = a.reduce((x, y) => x + y); A.step(`The total is ${T}.`, A.arr('nums', a)); if (T % 2) { A.step('An odd total cannot be halved.', A.vars({ total: T })); A.step('Impossible.', A.text('Result', false, 'bad')); return; } const P = [], V = (l, c) => [A.arr('nums', a, { hl: Object.fromEntries(P.map(i => [i, c])) }), A.vars({ 'still needed': l })]; A.step(`Search a selection with the sum ${T / 2}.`, V(T / 2, 'sel')); const f = (i, l) => { if (!l) { A.step('The half is reached exactly.', V(l, 'ok')); return true; } if (l < 0) { A.step('Too much: go back.', V(l, 'bad')); return false; } if (i === a.length) { A.step('No number is left: go back.', V(l, 'bad')); return false; } P.push(i); A.step(`Take ${a[i]}.`, V(l - a[i], 'cur')); if (f(i + 1, l - a[i])) return true; P.pop(); A.step(`Leave ${a[i]}.`, V(l, 'sel')); return f(i + 1, l); }; const r = f(0, T / 2); A.step(r ? 'The other numbers have the same sum.' : 'No selection works.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Possible', '[1,5,11,5]', () => run([1, 5, 11, 5]));
A.scenario('Odd total', '[1,2,4]', () => run([1, 2, 4]));
A.scenario('Even total, but impossible', '[1,2,5]', () => run([1, 2, 5]));
""",
        ),
        dict(
            name='0/1 knapsack on sums',
            idea='Can some subset reach half of the total? A boolean knapsack over sums answers that.',
            approach=r"""
**Subset sum.** If the total is odd, it is impossible. Otherwise `can[s]` says whether some subset sums to `s`; for each number `x`, update
`s` from `target` down to `x`: `can[s] |= can[s - x]` (going down uses each number once).

* Time: **O(n · S)** — S is half the total.
* Space: **O(S)** — one boolean array.
""",
            code=r"""
class PartitionEqualSubsetSum {
public:
    bool canPartition(const std::vector<int>& nums) {
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;
        int target = total / 2;
        std::vector<bool> can(target + 1);
        can[0] = true;
        for (int x : nums) {
            for (int s = target; s >= x; --s) can[s] = can[s] || can[s - x];
        }
        return can[target];
    }
};
""",
            trace=r"""
function run(nums) {
  const total = nums.reduce((s, x) => s + x, 0);
  A.step(`Add up all the numbers: ${total}. Two equal halves need an even total.`, A.arr('nums', nums), A.vars({ total }));
  if (total % 2) { A.step(`The total ${total} is odd, so it cannot be split evenly.`, A.arr('nums', nums), A.text('Result', 'false', 'bad')); return; }
  const target = total / 2, can = [true, ...new Array(target).fill(false)];
  A.step(`The total is ${total}, so each half must sum to ${target}. can[s] marks sums some subset can reach.`, A.arr('nums', nums), A.arr('can', can.map(v => (v ? 'T' : ''))));
  nums.forEach((x, i) => {
    const added = {}; for (let s = target; s >= x; s--) if (!can[s] && can[s - x]) { can[s] = true; added[s] = 'ok'; }
    A.step(`With ${x}: every reachable sum s also reaches s + ${x}.`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.arr('can', can.map(v => (v ? 'T' : '')), { hl: { ...Object.fromEntries(can.map((v, k) => [k, v ? 'sel' : ''])), ...added, [target]: can[target] ? 'ok' : 'alt' } }));
  });
  A.step(can[target] ? `${target} is reachable, so an equal split exists.` : `${target} is not reachable.`, A.text('Result', String(can[target]), can[target] ? 'ok' : 'bad'));
}
A.scenario('Possible', 'nums = [1,5,11,5]', () => run([1, 5, 11, 5]));
A.scenario('Impossible', 'nums = [1,2,3,5]', () => run([1, 2, 3, 5]));
""",
        ),
    ],
)
