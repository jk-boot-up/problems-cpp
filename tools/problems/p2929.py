"""2929. Distribute Candies Among Children II"""

PROBLEM = dict(
    num=2929,
    slug='distribute-candies-among-children-ii',
    title='Distribute Candies Among Children II',
    diff='Medium',
    topic='Math',
    spec=r"""
Return in how many ways `n` candies can be given to 3 children so that nobody gets more than `limit`.

**Example**
```
n = 5, limit = 2 → 3
n = 3, limit = 3 → 10
```

**Constraints**
* `1 <= n, limit <= 10^6`
""",
    test=r"""
static DistributeCandies solution;

TEST(examples) {
    expectEqual(3LL, solution.distributeCandies(5, 2));
    expectEqual(10LL, solution.distributeCandies(3, 3));
    expectEqual(0LL, solution.distributeCandies(7, 2));
    expectEqual(500001500001LL, solution.distributeCandies(1000000, 1000000));
}
""",
    versions=[
        dict(
            name='Loop over the first child',
            idea='For a fixed first share, the possible shares of the second child form an interval.',
            approach=r"""
**One loop, one formula.** With `rest` candies left, the second child gets between `max(0, rest - limit)` and `min(rest, limit)`. The third gets what remains.

* Time: **O(min(n, limit))** — one step per share of the first child.
* Space: **O(1)**
""",
            code=r"""
class DistributeCandies {
public:
    long long distributeCandies(int n, int limit) {
        long long total = 0;
        for (int first = 0; first <= std::min(n, limit); ++first) {
            int rest = n - first;
            total += std::max(0, std::min(rest, limit) - std::max(0, rest - limit) + 1);
        }
        return total;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n, l) {
  let s = 0; A.step(`${n} candies, at most ${l} per child.`, A.vars({ n, limit: l })); for (let f = 0; f <= Math.min(n, l); f++) { const r = n - f, a = Math.max(0, r - l), b = Math.min(r, l), w = Math.max(0, b - a + 1); s += w; const L = []; for (let x = a; x <= b; x++) L.push(`${f}+${x}+${r - x}`); A.step(w ? `First child ${f}: the second gets ${a === b ? a : `${a} to ${b}`}, ${w} way${w > 1 ? 's' : ''}.` : `First child ${f}: ${r} candies are too many for two children.`, A.arr('distributions', L, { noIdx: true }), A.vars({ total: s })); } A.step(`${s} ways.`, A.text('Result', s, 'ok'));
}
A.scenario('Every split allowed', 'n = 3, limit = 3', () => run(3, 3));
A.scenario('Two may exceed', 'n = 8, limit = 3', () => run(8, 3));
""",
        ),
        dict(
            name='Inclusion and exclusion',
            idea='Count all distributions, subtract those in which a child gets too much, and correct for double counting.',
            approach=r"""
**Stars and bars.** `n` candies can be split among 3 children in `(n + 2)(n + 1) / 2` ways. If one child surely gets more than the limit, give `limit + 1` candies in advance and distribute the rest freely. Subtract this 3 times, add back the cases with two such children 3 times, and subtract the case with all three.

* Time: **O(1)** — four terms.
* Space: **O(1)**
""",
            code=r"""
class DistributeCandies {
public:
    long long distributeCandies(int n, int limit) {
        int over = limit + 1;
        return ways(n) - 3 * ways(n - over) + 3 * ways(n - 2LL * over) - ways(n - 3LL * over);
    }

private:
    long long ways(long long candies) { return candies < 0 ? 0 : (candies + 2) * (candies + 1) / 2; }
};
""",
            trace=r"""
function run(n, l) {
  const W = c => (c < 0 ? 0 : (c + 2) * (c + 1) / 2); let s = 0; A.step(`${n} candies, at most ${l} per child.`, A.vars({ n, limit: l })); [[1, 'without a limit'], [-3, 'one child has too much (3 choices)'], [3, 'two children have too much (3 choices)'], [-1, 'all three have too much']].forEach(([f, t], i) => { const c = n - i * (l + 1), w = W(c); s += f * w; A.step(`${t[0].toUpperCase() + t.slice(1)}: ${c < 0 ? 'not enough candies, 0 ways' : `${c} free candies, ${w} ways`}.`, A.vars({ 'free candies': Math.max(c, 0), ways: w, factor: f, total: s })); }); A.step(`${s} ways.`, A.text('Result', s, 'ok'));
}
A.scenario('Tight limit', 'n = 5, limit = 2', () => run(5, 2));
A.scenario('Two may exceed', 'n = 8, limit = 3', () => run(8, 3));
""",
        ),
    ],
)
