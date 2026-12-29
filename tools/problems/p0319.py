"""319. Bulb Switcher"""

PROBLEM = dict(
    num=319,
    slug='bulb-switcher',
    title='Bulb Switcher',
    diff='Medium',
    topic='Math',
    spec=r"""
There are `n` bulbs, all off. In round `i` (for `i = 1..n`) you toggle every `i`-th bulb. Return how many bulbs are on after `n` rounds.

**Example**
```
n = 3 → 1
n = 0 → 0
n = 1 → 1
```

**Constraints**
* `0 <= n <= 10^9`
""",
    test=r"""
static BulbSwitcher solution;

static void bulbs(int n, int expected) { expectEqual(expected, solution.bulbSwitch(n)); }

TEST(bulbsTable) {
    bulbs(0, 0);
    bulbs(1, 1);
    bulbs(3, 1);
    bulbs(4, 2);
    bulbs(10, 3);
    bulbs(99, 9);
    bulbs(100, 10);
    bulbs(1000000000, 31622);
}

TEST(matchesSimulation) {
    for (int n = 0; n <= 60; ++n) {
        std::vector<bool> on(n + 1);
        for (int i = 1; i <= n; ++i)
            for (int k = i; k <= n; k += i) on[k] = !on[k];
        int c = 0;
        for (int k = 1; k <= n; ++k)
            if (on[k]) ++c;
        expectEqual(c, solution.bulbSwitch(n));
    }
}
""",
    versions=[
        dict(
            name='Count the squares one by one',
            idea='A bulb stays on only if its number is a square, so go from square to square.',
            approach=r"""
**Why squares?** Bulb `b` is toggled once for each divisor of `b`. Divisors come in pairs such as 2 · 6 = 12, so their number is even, except for squares, where one divisor is paired with itself. Simulating all rounds would take O(n log n) steps, which is too slow for `n` up to 10⁹. The next square after `r²` is `2r + 1` further.

* Time: **O(√n)** — one step per square; the chart shows the next larger class.
* Space: **O(1)**
""",
            code=r"""
class BulbSwitcher {
public:
    int bulbSwitch(int n) {
        int count = 0;
        for (long long square = 1; square <= n; square += 2LL * count + 1) ++count;
        return count;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const D = b => [...Array(b).keys()].map(i => i + 1).filter(d => b % d === 0), L = [...Array(n + 1).keys()]; A.step('A bulb is toggled once per divisor.', A.arr('bulbs', L)); for (const b of [n % 2 ? n - 1 : n, 4]) A.step(`Bulb ${b}: divisors ${D(b).join(', ')}, so ${D(b).length} toggles. It ends ${D(b).length % 2 ? 'on' : 'off'}.`, A.arr('bulbs', L, { hl: { [b]: D(b).length % 2 ? 'ok' : 'bad' } })); let c = 0; const H = {}; for (let s = 1; s <= n; s += 2 * c + 1) { c++; H[s] = 'ok'; A.step(`${c} · ${c} = ${s}: this bulb stays on. The next square is ${2 * c + 1} further.`, A.arr('bulbs', L, { hl: { ...H } }), A.vars({ count: c })); } A.step(`${c} bulbs are on.`, A.text('Result', c, 'ok'));
}
A.scenario('Ten bulbs', 'n = 10', () => run(10));
A.scenario('Twenty bulbs', 'n = 20', () => run(20));
""",
        ),
        dict(
            name='Count perfect squares',
            idea='Bulb i is toggled once per divisor; only perfect squares have an odd number of divisors.',
            approach=r"""
**Divisors pair up.** Bulb `k` is toggled in every round `d` that divides `k`. Divisors come in pairs `d` and `k / d`, except when
`d = √k`. So bulb `k` ends on exactly when `k` is a perfect square, and there are `⌊√n⌋` of those up to `n`.

* Time: **O(1)** — one square root.
* Space: **O(1)**.
""",
            code=r"""
class BulbSwitcher {
public:
    int bulbSwitch(int n) {
        int r = static_cast<int>(std::sqrt(n));
        while (static_cast<long long>(r) * r > n) --r;
        while (static_cast<long long>(r + 1) * (r + 1) <= n) ++r;
        return r;
    }
};
""",
            trace=r"""
function run(n) {
  const on = new Array(n).fill(false), view = () => A.arr('bulbs 1..n', on.map(b => (b ? 'on' : 'off')), { noIdx: true, hl: Object.fromEntries(on.map((b, i) => [i, b ? 'ok' : 'dim'])) });
  A.step(`${n} bulbs start off.`, view());
  for (let r = 1; r <= n; r++) {
    for (let k = r; k <= n; k += r) on[k - 1] = !on[k - 1];
    if (r <= 4 || r === n) A.step(`Round ${r}: toggle every ${r === 1 ? '' : r + '-th '}bulb${r === 1 ? '' : ''}.`, view(), A.vars({ round: r, on: on.filter(Boolean).length }));
  }
  const sq = on.map((b, i) => (b ? i + 1 : 0)).filter(Boolean);
  A.step(`The bulbs left on are ${sq.join(', ')}: the perfect squares, whose divisors cannot all pair up.`, view());
  A.step(`⌊√${n}⌋ = ${Math.floor(Math.sqrt(n))}.`, A.text('Result', Math.floor(Math.sqrt(n)), 'ok'));
}
A.scenario('Ten bulbs', 'n = 10', () => run(10));
""",
        ),
    ],
)
