"""754. Reach a Number"""

PROBLEM = dict(
    num=754,
    slug='reach-a-number',
    title='Reach a Number',
    diff='Medium',
    topic='Math',
    spec=r"""
You start at 0. Move number `i` goes `i` steps to the left or to the right. Return the fewest moves to land exactly on `target`.

**Example**
```
2 → 3   (1 − 2 + 3)
3 → 2   (1 + 2)
```

**Constraints**
* `-10^9 <= target <= 10^9`, `target != 0`
""",
    test=r"""
static ReachNumber solution;

TEST(examples) {
    expectEqual(3, solution.reachNumber(2));
    expectEqual(2, solution.reachNumber(3));
    expectEqual(1, solution.reachNumber(-1));
    expectEqual(5, solution.reachNumber(5));
    expectEqual(44723, solution.reachNumber(1000000000));
}
""",
    versions=[
        dict(
            name='Add moves one by one',
            idea='Increase the sum until it is large enough and has the right parity.',
            approach=r"""
**Simple loop.** Same condition, without the formula. The number of moves grows only with the square root of the target.

* Time: **O(√t)** — `t` is the absolute target.
* Space: **O(1)**
""",
            code=r"""
class ReachNumber {
public:
    int reachNumber(int target) {
        int t = std::abs(target), sum = 0, k = 0;
        while (sum < t || (sum - t) % 2 != 0) sum += ++k;
        return k;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(t) {
  let s = 0, k = 0; const g = Math.abs(t); A.step(`Add moves until the sum is at least ${g} and the difference is even.`, A.vars({ sum: 0 })); while (s < g || (s - g) % 2) { s += ++k; A.step(`Move ${k}: sum ${s}. ${s < g ? 'Too small.' : (s - g) % 2 ? `${s - g} too far, odd.` : `${s - g} too far, even: done.`}`, A.arr('moves', [...Array(k).keys()].map(i => i + 1), { noIdx: true, hl: { [k - 1]: 'cur' } }), A.vars({ sum: s })); } A.step(`${k} moves.`, A.text('Result', k, 'ok'));
}
A.scenario('Two extra moves', 'target = 5', () => run(5));
""",
        ),
        dict(
            name='Parity of the overshoot',
            idea='Go right until the target is reached or passed by an even distance; then flipping one move fixes it.',
            approach=r"""
**Flipping changes the sum by an even number.** By symmetry use `|target|`. Turning move `i` around lowers the sum by `2i`. So `k` moves work exactly if `1 + … + k >= target` and the difference is even. A formula gives the smallest `k` that is large enough; at most two more moves repair the parity.

* Time: **O(1)** — a square root and at most two steps.
* Space: **O(1)**
""",
            code=r"""
class ReachNumber {
public:
    int reachNumber(int target) {
        long long t = std::abs(target);
        long long k = static_cast<long long>(std::ceil((std::sqrt(8.0 * t + 1) - 1) / 2));
        while ((k * (k + 1) / 2 - t) % 2 != 0) ++k;
        return static_cast<int>(k);
    }
};
""",
            trace=r"""
function run(t) {
  const g = Math.abs(t); A.step(`Target ${t}: by symmetry, use ${g}.`, A.vars({ target: g })); let k = Math.ceil((Math.sqrt(8 * g + 1) - 1) / 2), s = k * (k + 1) / 2; A.step(`The first sum that is large enough: 1 + … + ${k} = ${s}.`, A.arr('moves', [...Array(k).keys()].map(i => i + 1), { noIdx: true }), A.vars({ sum: s, over: s - g })); while ((s - g) % 2) { A.step(`${s - g} too far is odd: one more move.`, A.vars({ moves: k, sum: s, over: s - g })); k++; s += k; A.step(`Now ${k} moves with the sum ${s}.`, A.arr('moves', [...Array(k).keys()].map(i => i + 1), { noIdx: true }), A.vars({ sum: s, over: s - g })); } let h = (s - g) / 2; const m = [...Array(k).keys()].map(i => i + 1), hl = {}; for (let i = k; i > 0; i--) if (i <= h) { h -= i; m[i - 1] = -i; hl[i - 1] = 'ok'; } A.step(s === g ? 'Exactly on the target: nothing to flip.' : `${s - g} too far is even: flip moves that add up to ${(s - g) / 2}.`, A.arr('moves', m, { noIdx: true, hl })); A.step(`${k} moves.`, A.text('Result', k, 'ok'));
}
A.scenario('Flip one move', 'target = 2', () => run(2));
A.scenario('Two extra moves', 'target = 5', () => run(5));
A.scenario('Exact sum', 'target = -10', () => run(-10));
""",
        ),
    ],
)
