"""390. Elimination Game"""

PROBLEM = dict(
    num=390,
    slug='elimination-game',
    title='Elimination Game',
    diff='Medium',
    topic='Math',
    spec=r"""
From the list `1 … n`, remove the first number and every second one after it, from left to right. Then do the same from right to left, and so on, until one number is left. Return it.

**Example**
```
n = 9 → 6
n = 1 → 1
```

**Constraints**
* `1 <= n <= 10^9`
""",
    test=r"""
static EliminationGame solution;

TEST(examples) {
    expectEqual(6, solution.lastRemaining(9));
    expectEqual(1, solution.lastRemaining(1));
    expectEqual(8, solution.lastRemaining(10));
    expectEqual(54, solution.lastRemaining(100));
}
""",
    versions=[
        dict(
            name='Remove them really',
            idea='Keep the list and build the next one in each round.',
            approach=r"""
**Simulation.** A round from the right is a round on the reversed list. The lists get shorter by half, so the total work is `n + n/2 + n/4 + …`.

* Time: **O(n)** — less than `2n` steps together.
* Space: **O(n)** — the list.
""",
            code=r"""
class EliminationGame {
public:
    int lastRemaining(int n) {
        std::vector<int> list(n);
        for (int i = 0; i < n; ++i) list[i] = i + 1;
        int count = n;
        while (count > 1) {
            count /= 2;
            std::vector<int> next(count);  // written in reverse, so the next round starts on the left again
            for (int i = 0; i < count; ++i) next[count - 1 - i] = list[2 * i + 1];
            list = std::move(next);
        }
        return list[0];
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n) {
  let L = [...Array(n).keys()].map(i => i + 1); A.step(`Numbers 1 to ${n}.`, A.arr('list', L, { noIdx: true })); while (L.length > 1) { A.step('Remove the first number and every second one after it.', A.arr('list', L, { noIdx: true, hl: Object.fromEntries(L.map((_, i) => [i, i % 2 ? 'ok' : 'bad'])) })); L = L.filter((_, i) => i % 2).reverse(); if (L.length > 1) A.step('Reverse the rest for the next round.', A.arr('list', L, { noIdx: true })); } A.step(`${L[0]} is left.`, A.text('Result', L[0], 'ok'));
}
A.scenario('Odd count', 'n = 9', () => run(9));
""",
        ),
        dict(
            name='Track only the first number',
            idea='After each round, the rest is described by its first number, the step and the count.',
            approach=r"""
**Arithmetic sequence.** The remaining numbers always have equal distances. The first number changes if the round starts on the left, or if it starts on the right and the count is odd (then the first one is hit too). In these cases, it moves by one step. After each round, the step doubles and the count is halved.

* Time: **O(log n)** — half of the numbers disappear in each round.
* Space: **O(1)**
""",
            code=r"""
class EliminationGame {
public:
    int lastRemaining(int n) {
        int first = 1, step = 1;
        bool fromLeft = true;
        for (int count = n; count > 1; count /= 2) {
            if (fromLeft || count % 2 == 1) first += step;
            step *= 2;
            fromLeft = !fromLeft;
        }
        return first;
    }
};
""",
            trace=r"""
function run(n) {
  let f = 1, s = 1, c = n, l = true, L = [...Array(n).keys()].map(i => i + 1); const V = () => A.vars({ first: f, step: s, count: c }); A.step(`Numbers 1 to ${n}.`, A.arr('list', L, { noIdx: true }), V()); while (c > 1) { const h = {}; L.forEach((_, i) => { if ((l ? i : c - 1 - i) % 2 === 0) h[i] = 'bad'; }); A.step(`Remove from the ${l ? 'left' : 'right'}.`, A.arr('list', L, { noIdx: true, hl: h }), V()); const m = l || c % 2 === 1; if (m) f += s; L = L.filter((_, i) => !(i in h)); s *= 2; c = Math.floor(c / 2); A.step(`The first number ${m ? 'moved' : 'did not change, because the count was even'}. The step doubles.`, A.arr('list', L, { noIdx: true, hl: { 0: 'ok' } }), V()); l = !l; } A.step(`${f} is left.`, A.text('Result', f, 'ok'));
}
A.scenario('Odd count', 'n = 9', () => run(9));
A.scenario('Even count', 'n = 14', () => run(14));
""",
        ),
    ],
)
