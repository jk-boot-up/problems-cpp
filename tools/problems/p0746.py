"""746. Min Cost Climbing Stairs"""

PROBLEM = dict(
    num=746,
    slug='min-cost-climbing-stairs',
    title='Min Cost Climbing Stairs',
    diff='Easy',
    topic='1D DP',
    spec=r"""
`cost[i]` is the price of stepping off stair `i`; from there you climb 1 or 2 stairs. You may start at stair 0 or 1. Return the minimum cost
to reach the top (just past the last stair).

**Example**
```
[10,15,20] → 15,   [1,100,1,1,1,100,1,1,100,1] → 6
```

**Constraints**
* `2 <= cost.length <= 1000`
""",
    test=r"""
static MinCostClimbingStairs solution;

TEST(examples) {
    expectEqual(15, solution.minCostClimbingStairs({10, 15, 20}));
    expectEqual(6, solution.minCostClimbingStairs({1, 100, 1, 1, 1, 100, 1, 1, 100, 1}));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='The cost to reach a step comes from one or two steps below.',
            approach=r"""
**Direct translation.** Leaving step `i` costs `cost[i]`. The goal is one step above the last one. The same steps are computed many times.

* Time: **O(2ⁿ)** — two calls per step.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class MinCostClimbingStairs {
public:
    int minCostClimbingStairs(const std::vector<int>& cost) { return reach(cost, static_cast<int>(cost.size())); }

private:
    int reach(const std::vector<int>& cost, int step) {
        if (step < 2) return 0;
        return std::min(reach(cost, step - 1) + cost[step - 1], reach(cost, step - 2) + cost[step - 2]);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(c) {
  const n = c.length, S = []; let k = 0; const V = i => [A.arr('cost', c, { hl: i < n ? { [i]: 'cur' } : {} }), A.stack('open calls', S), A.vars({ calls: k })]; A.step(`The top is step ${n}.`, V(n)); const f = i => { k++; S.push(`step ${i}`); if (i < 2) { A.step(`Step ${i} is a free start.`, V(i)); S.pop(); return 0; } const a = f(i - 1) + c[i - 1], b = f(i - 2) + c[i - 2], m = Math.min(a, b); A.step(`${i === n ? 'Top' : `Step ${i}`}: the smaller of ${a} and ${b} is ${m}.`, V(i)); S.pop(); return m; }, r = f(n); A.step(`${r} after ${k} calls.`, A.text('Result', r, 'ok'));
}
A.scenario('Three steps', '[10,15,20]', () => run([10, 15, 20]));
A.scenario('Repeated calls', '[1,5,1,1]', () => run([1, 5, 1, 1]));
""",
        ),
        dict(
            name='Table',
            idea='Store the lowest cost to reach each step.',
            approach=r"""
**Bottom-up DP.** Steps 0 and 1 are free. Each further value needs only the two before it, so two variables would be enough.

* Time: **O(n)** — one comparison per step.
* Space: **O(n)** — the table.
""",
            code=r"""
class MinCostClimbingStairs {
public:
    int minCostClimbingStairs(const std::vector<int>& cost) {
        std::vector<int> reach(cost.size() + 1);
        for (int i = 2; i <= std::ssize(cost); ++i)
            reach[i] = std::min(reach[i - 1] + cost[i - 1], reach[i - 2] + cost[i - 2]);
        return reach[std::ssize(cost)];
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(c) {
  const n = c.length, R = Array(n + 1).fill(''); R[0] = R[1] = 0; A.step('You may begin at step 0 or 1 for free.', A.arr('cost', c), A.arr('reach', R, { hl: { 0: 'ok', 1: 'ok' } })); for (let i = 2; i <= n; i++) { const a = R[i - 1] + c[i - 1], b = R[i - 2] + c[i - 2]; R[i] = Math.min(a, b); A.step(`${i === n ? 'Top' : `Step ${i}`}: ${R[i - 1]} + ${c[i - 1]} or ${R[i - 2]} + ${c[i - 2]}, so ${R[i]}.`, A.arr('cost', c, { hl: { [i - 1]: a <= b ? 'sel' : 'alt', [i - 2]: a <= b ? 'alt' : 'sel' } }), A.arr('reach', R, { hl: { [i]: 'ok' } })); } A.step(`${R[n]}.`, A.text('Result', R[n], 'ok'));
}
A.scenario('Three steps', '[10,15,20]', () => run([10, 15, 20]));
A.scenario('Expensive steps', '[1,100,1,1,1,100,1,1,100,1]', () => run([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]));
""",
        ),
        dict(
            name='Two rolling values',
            idea='Reaching step i costs the cheaper of coming from i−1 or i−2, plus what you pay to leave that step.',
            approach=r"""
**DP.** `reach(i) = min(reach(i-1) + cost[i-1], reach(i-2) + cost[i-2])` with `reach(0) = reach(1) = 0`; answer `reach(n)`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two values.
""",
            code=r"""
class MinCostClimbingStairs {
public:
    int minCostClimbingStairs(const std::vector<int>& cost) {
        int a = 0, b = 0;  // cheapest cost to stand on step i-2 and i-1
        for (int i = 2; i <= std::ssize(cost); ++i) {
            int c = std::min(b + cost[i - 1], a + cost[i - 2]);
            a = b;
            b = c;
        }
        return b;
    }
};
""",
            trace=r"""
function run(cost) {
  const reach = [0, 0];
  A.step('Standing on step 0 or 1 is free. reach[i] is the cheapest way to stand on step i.', A.arr('cost', cost), A.arr('reach', reach));
  for (let i = 2; i <= cost.length; i++) {
    const one = reach[i - 1] + cost[i - 1], two = reach[i - 2] + cost[i - 2]; reach.push(Math.min(one, two));
    A.step(`Step ${i}${i === cost.length ? ' (the top)' : ''}: from step ${i - 1} costs ${one}, from step ${i - 2} costs ${two}. Take ${reach[i]}.`, A.arr('cost', cost, { hl: { [i - 1]: one <= two ? 'ok' : 'dim', [i - 2]: two < one ? 'ok' : 'dim' } }), A.arr('reach', reach, { hl: { [i]: 'cur' } }));
  }
  A.step(`Minimum cost: ${reach[cost.length]}.`, A.text('Result', reach[cost.length], 'ok'));
}
A.scenario('Three steps', 'cost = [10,15,20]', () => run([10, 15, 20]));
""",
        ),
    ],
)
