"""377. Combination Sum IV"""

PROBLEM = dict(
    num=377,
    slug='combination-sum-iv',
    title='Combination Sum IV',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Given distinct positive integers `nums` and a `target`, return the number of **ordered** sequences of numbers from `nums` (repeats allowed)
that add up to `target`. The answer fits in a 32-bit integer.

**Example**
```
nums = [1,2,3], target = 4 → 7
   (1,1,1,1) (1,1,2) (1,2,1) (1,3) (2,1,1) (2,2) (3,1)
nums = [9], target = 3 → 0
```

**Constraints**
* `1 <= nums.length <= 200`, `1 <= nums[i], target <= 1000`
""",
    test=r"""
static CombinationSumIV solution;

TEST(examples) {
    expectEqual(7, solution.combinationSum4({1, 2, 3}, 4));
    expectEqual(0, solution.combinationSum4({9}, 3));
    expectEqual(1, solution.combinationSum4({1}, 1));
    expectEqual(181997601, solution.combinationSum4({1, 2, 3}, 32));
    expectEqual(1132436852, solution.combinationSum4({2, 1, 3}, 35));
}
""",
    versions=[
        dict(
            name='Recursion with memory',
            idea='Choose the first number and store the result for each rest.',
            approach=r"""
**Top-down.** The number of sequences for a rest does not depend on the numbers chosen before. Without the memory, the number of calls would grow exponentially. Only rests that can be reached are computed.

* Time: **O(target · n)** — `n` choices per rest.
* Space: **O(target)** — memory and recursion depth.
""",
            code=r"""
class CombinationSumIV {
public:
    int combinationSum4(const std::vector<int>& nums, int target) {
        std::vector<std::optional<int>> memo(target + 1);
        return count(nums, target, memo);
    }

private:
    int count(const std::vector<int>& nums, int rest, std::vector<std::optional<int>>& memo) {
        if (rest == 0) return 1;
        if (memo[rest].has_value()) return *memo[rest];
        unsigned ways = 0;  // may wrap around for branches that are too large to be asked for
        for (int x : nums)
            if (x <= rest) ways += count(nums, rest - x, memo);
        return *(memo[rest] = static_cast<int>(ways));
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, t) {
  const M = Array(t + 1).fill(''), S = []; const V = r => [A.arr('nums', a), A.arr('memory', M, { hl: { [r]: 'cur' } }), A.stack('open rests', S)]; A.step(`In how many ways can ${t} be reached?`, V(t)); const f = r => { if (!r) return 1; if (M[r] !== '') { A.step(`Rest ${r}: ${M[r]} is already stored.`, V(r)); return M[r]; } S.push(r); A.step(`Rest ${r}: try ${a.filter(x => x <= r).join(', ') || 'nothing, all numbers are too large'}.`, V(r)); let w = 0; for (const x of a) if (x <= r) w += f(r - x); M[r] = w; A.step(`Rest ${r}: ${w} way${w === 1 ? '' : 's'}.`, V(r)); S.pop(); return w; }, r = f(t); A.step(`${r}.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Seven ways', '[1,2,3], target 4', () => run([1, 2, 3], 4));
A.scenario('Unreachable', '[9], target 3', () => run([9], 3));
""",
        ),
        dict(
            name='DP over the target',
            idea='Order matters, so ways(t) sums ways(t − x) over every choice x of the last number.',
            approach=r"""
**Last element.** `ways[0] = 1` (the empty sequence). For `t = 1..target`, every sequence summing to `t` ends in some `x`, so
`ways[t] = Σ ways[t - x]` over `x <= t`. Some unused intermediate values can overflow an `int`, which is undefined in C++; `unsigned` numbers wrap around and are exact
modulo `2^32`, so the guaranteed-small final answer is still correct.

* Time: **O(target · n)** — `n` choices for each sum up to the target.
* Space: **O(target)** — one entry per sum.
""",
            code=r"""
class CombinationSumIV {
public:
    int combinationSum4(const std::vector<int>& nums, int target) {
        std::vector<unsigned> ways(target + 1);
        ways[0] = 1;
        for (int t = 1; t <= target; ++t)
            for (int x : nums)
                if (x <= t) ways[t] += ways[t - x];
        return static_cast<int>(ways[target]);
    }
};
""",
            trace=r"""
function run(nums, target) {
  const w = new Array(target + 1).fill(0); w[0] = 1;
  A.step('ways[0] = 1: the empty sequence. Every longer sequence is a shorter one plus a last number.', A.arr('nums', nums), A.arr('ways', w, { hl: { 0: 'ok' } }));
  for (let t = 1; t <= target; t++) {
    const used = nums.filter(x => x <= t), hl = { [t]: 'ok' };
    used.forEach(x => { w[t] += w[t - x]; hl[t - x] = 'cur'; });
    A.step(`ways[${t}] = ${used.length ? used.map(x => `ways[${t - x}]`).join(' + ') : '0'} = ${w[t]}.`, A.arr('ways', w, { hl }));
  }
  A.step(`${w[target]} ordered sequences add up to ${target}.`, A.text('Result', w[target], 'ok'));
}
A.scenario('Example', '[1,2,3], target 4', () => run([1, 2, 3], 4));
A.scenario('Unreachable', '[9], target 3', () => run([9], 3));
""",
        ),
    ],
)
