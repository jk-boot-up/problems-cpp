"""991. Broken Calculator"""

PROBLEM = dict(
    num=991,
    slug='broken-calculator',
    title='Broken Calculator',
    diff='Medium',
    topic='Greedy',
    spec=r"""
A calculator shows `startValue`. It can only double the number or subtract 1. Return the fewest operations to reach `target`.

**Example**
```
2 → 3 : 2   (2, 4, 3)
5 → 8 : 2   (5, 4, 8)
3 → 10: 3   (3, 6, 5, 10)
```

**Constraints**
* `1 <= startValue, target <= 10^9`
""",
    test=r"""
static BrokenCalculator solution;

TEST(examples) {
    expectEqual(2, solution.brokenCalc(2, 3));
    expectEqual(2, solution.brokenCalc(5, 8));
    expectEqual(3, solution.brokenCalc(3, 10));
    expectEqual(7, solution.brokenCalc(10, 3));
}
""",
    versions=[
        dict(
            name='Breadth-first search',
            idea='Explore all numbers reachable with one, two, three … operations.',
            approach=r"""
**Forward search.** Each number leads to its double and to itself minus 1. Numbers above twice the target (or the start) are never useful, since only subtraction would bring them back.

* Time: **O(target + startValue)** — each number is visited once.
* Space: **O(target + startValue)** — visited marks and queue.
""",
            code=r"""
class BrokenCalculator {
public:
    int brokenCalc(int startValue, int target) {
        int limit = std::max(startValue, 2 * target);
        std::vector<bool> seen(limit + 1);
        std::queue<int> queue;
        queue.push(startValue);
        seen[startValue] = true;
        for (int steps = 0;; ++steps) {
            for (int left = std::ssize(queue); left > 0; --left) {
                int x = queue.front();
                queue.pop();
                if (x == target) return steps;
                for (int y : std::vector<int>{2 * x, x - 1}) {
                    if (y < 1 || y > limit || seen[y]) continue;
                    seen[y] = true;
                    queue.push(y);
                }
            }
        }
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s, t) {
  const S = new Set([s]); let L = [s]; A.step(`Start at ${s} and look for ${t}.`, A.arr('reached', L, { noIdx: true })); for (let k = 1; ; k++) { const N = []; for (const x of L) for (const y of [2 * x, x - 1]) if (y > 0 && y <= 2 * t && !S.has(y)) { S.add(y); N.push(y); } L = N; A.step(`After ${k} operation${k > 1 ? 's' : ''}: ${N.join(', ')}.`, A.arr('new numbers', N, { noIdx: true, hl: { [N.indexOf(t)]: 'ok' } })); if (N.includes(t)) { A.step(`${k} operations.`, A.text('Result', k, 'ok')); return; } }
}
A.scenario('Three operations', 'from 3 to 10', () => run(3, 10));
""",
        ),
        dict(
            name='Work backwards from the target',
            idea='Backwards, halving is only possible for even numbers, so there is almost no choice.',
            approach=r"""
**Reverse the operations.** From the target, one can add 1 or halve an even number. While it is larger than the start: an odd number must be increased; an even one should be halved at once, because adding twice before halving is never better than halving and adding once. When it is not larger any more, only adding 1 helps.

* Time: **O(log target)** — a halving at least every second step.
* Space: **O(1)**
""",
            code=r"""
class BrokenCalculator {
public:
    int brokenCalc(int startValue, int target) {
        int operations = 0;
        while (target > startValue) {
            target = target % 2 == 0 ? target / 2 : target + 1;
            ++operations;
        }
        return operations + startValue - target;
    }
};
""",
            trace=r"""
function run(s, t) {
  const P = [t]; let n = 0; A.step(`Go backwards from ${t} to ${s}.`, A.arr('way', P)); while (t > s) { const e = t % 2 === 0; t = e ? t / 2 : t + 1; n++; P.push(t); A.step(e ? `Even: halve it to ${t}.` : `Odd: add 1 to get ${t}.`, A.arr('way', P, { hl: { [P.length - 1]: 'cur' } }), A.vars({ operations: n })); } A.step(s === t ? 'The start value is reached exactly.' : `${t} is below ${s}: ${s - t} times add 1.`, A.arr('way', P), A.vars({ operations: n + s - t })); n += s - t; A.step(`${n} operations.`, A.text('Result', n, 'ok'));
}
A.scenario('Odd steps in between', 'from 3 to 21', () => run(3, 21));
A.scenario('Overshoot at the end', 'from 5 to 16', () => run(5, 16));
""",
        ),
    ],
)
