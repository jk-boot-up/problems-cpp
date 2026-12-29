"""1518. Water Bottles"""

PROBLEM = dict(
    num=1518,
    slug='water-bottles',
    title='Water Bottles',
    diff='Easy',
    topic='Math',
    spec=r"""
You have `numBottles` full bottles. `numExchange` empty ones can be exchanged for a full one. Return how many bottles you can drink.

**Example**
```
9, 3  → 13
15, 4 → 19
```

**Constraints**
* `1 <= numBottles <= 100`, `2 <= numExchange <= 100`
""",
    test=r"""
static WaterBottles solution;

TEST(examples) {
    expectEqual(13, solution.numWaterBottles(9, 3));
    expectEqual(19, solution.numWaterBottles(15, 4));
    expectEqual(1, solution.numWaterBottles(1, 2));
    expectEqual(3, solution.numWaterBottles(2, 2));
}
""",
    versions=[
        dict(
            name='Simulate the exchanges',
            idea='Exchange as many empty bottles as possible in each round.',
            approach=r"""
**Rounds.** In each round, `empty / x` new bottles are drunk; they and the remainder are the empty bottles of the next round.

* Time: **O(log n)** — the number of empty bottles shrinks by a factor each round.
* Space: **O(1)**
""",
            code=r"""
class WaterBottles {
public:
    int numWaterBottles(int numBottles, int numExchange) {
        int drunk = numBottles, empty = numBottles;
        while (empty >= numExchange) {
            int full = empty / numExchange;
            drunk += full;
            empty = empty % numExchange + full;
        }
        return drunk;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n, x) {
  let d = n, e = n; A.step(`Drink all ${n} bottles.`, A.vars({ drunk: d, empty: e })); while (e >= x) { const f = Math.floor(e / x), r = e % x; A.step(`${e} empty bottles give ${f} full one${f > 1 ? 's' : ''}; ${r} stay${r === 1 ? 's' : ''} over.`, A.vars({ full: f, over: r })); d += f; e = r + f; A.step('Drink them.', A.vars({ drunk: d, empty: e })); } A.step(`${e} empty bottle${e > 1 ? 's are' : ' is'} not enough. Total ${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Fifteen bottles', '15 bottles, exchange 4', () => run(15, 4));
""",
        ),
        dict(
            name='Each exchange costs x − 1 bottles',
            idea='An exchange takes x empty bottles and gives one back later, so the number of exchanges is a division.',
            approach=r"""
**Net loss per exchange.** After drinking the new bottle, you have it empty again, so each exchange loses `x - 1` bottles. You can go on while at least `x` are left, which means that at least one always remains: `(n - 1) / (x - 1)` exchanges.

* Time: **O(1)** — one division.
* Space: **O(1)**
""",
            code=r"""
class WaterBottles {
public:
    int numWaterBottles(int numBottles, int numExchange) { return numBottles + (numBottles - 1) / (numExchange - 1); }
};
""",
            trace=r"""
function run(n, x) {
  A.step(`Drink all ${n} bottles.`, A.vars({ drunk: n, empty: n })); let e = n, d = n, k = 0; while (e >= x) { e -= x - 1; d++; k++; A.step(`Exchange ${x} empty ones, drink the new one, and keep it empty: ${x - 1} fewer.`, A.vars({ drunk: d, empty: e, exchanges: k })); } A.step(`The number of exchanges is (${n} − 1) / (${x} − 1), rounded down: ${k}.`, A.vars({ exchanges: k })); A.step(`${n} + ${k} = ${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Nine bottles', '9 bottles, exchange 3', () => run(9, 3));
A.scenario('Fifteen bottles', '15 bottles, exchange 4', () => run(15, 4));
""",
        ),
    ],
)
