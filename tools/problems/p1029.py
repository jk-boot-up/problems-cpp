"""1029. Two City Scheduling"""

PROBLEM = dict(
    num=1029,
    slug='two-city-scheduling',
    title='Two City Scheduling',
    diff='Medium',
    topic='Greedy',
    spec=r"""
`2n` people are interviewing; `costs[i] = [aCost, bCost]` is the cost of flying person `i` to city A or B. Exactly `n` people must go to
each city. Return the minimum total cost.

**Example**
```
[[10,20],[30,200],[400,50],[30,20]] → 110   (A: 10, 30; B: 50, 20)
```

**Constraints**
* `2 <= costs.length <= 100`, even
""",
    test=r"""
static TwoCityScheduling solution;

TEST(examples) {
    expectEqual(110, solution.twoCitySchedCost({{10, 20}, {30, 200}, {400, 50}, {30, 20}}));
    expectEqual(1859,
                solution.twoCitySchedCost({{259, 770}, {448, 54}, {926, 667}, {184, 139}, {840, 118}, {577, 469}}));
    expectEqual(3086,
                solution.twoCitySchedCost(
                    {{515, 563}, {451, 713}, {537, 709}, {343, 819}, {855, 779}, {457, 60}, {650, 359}, {631, 42}}));
}
""",
    versions=[
        dict(
            name='Table by people in the first city',
            idea='Decide for each person, knowing how many went to city A so far.',
            approach=r"""
**DP.** `best[a]` is the lowest cost with `a` people in city A; the others are in city B. Each person continues either from `a - 1` (goes to A) or from `a` (goes to B). Going down with `a` keeps the old values intact.

* Time: **O(n²)** — up to `n / 2` counts per person.
* Space: **O(n)** — one row.
""",
            code=r"""
class TwoCityScheduling {
public:
    int twoCitySchedCost(const std::vector<std::vector<int>>& costs) {
        int half = std::ssize(costs) / 2, far = INT_MAX / 2;
        std::vector<int> best(half + 1, far);
        best[0] = 0;
        for (int i = 0; i < std::ssize(costs); ++i) {
            for (int a = std::min(half, i + 1); a >= 0; --a) {
                int toB = i - a < half ? best[a] + costs[i][1] : far;
                int toA = a > 0 ? best[a - 1] + costs[i][0] : far;
                best[a] = std::min(far, std::min(toA, toB));
            }
        }
        return best[half];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(C) {
  const h = C.length / 2, F = Infinity, s = v => (v === F ? '–' : v); let B = Array(h + 1).fill(F); B[0] = 0; A.step(`${h} people go to each city.`, A.grid('cost in A, cost in B', C), A.arr('best with a people in A', B.map(s))); C.forEach(([x, y], i) => { const N = B.map((v, a) => Math.min(a ? B[a - 1] + x : F, i - a < h ? v + y : F)); B = N; A.step(`Person ${i}: ${x} for A or ${y} for B.`, A.grid('cost in A, cost in B', C, { hl: { [`${i},0`]: 'cur', [`${i},1`]: 'cur' } }), A.arr('best with a people in A', B.map(s))); }); A.step(`${h} people in A: ${B[h]}.`, A.arr('best with a people in A', B.map(s), { hl: { [h]: 'ok' } }), A.text('Result', B[h], 'ok'));
}
A.scenario('Four people', '[[10,20],[30,200],[400,50],[30,20]]', () => run([[10, 20], [30, 200], [400, 50], [30, 20]]));
""",
        ),
        dict(
            name='Sort by cost difference',
            idea='Sort people by how much cheaper city A is for them; send the first half to A and the rest to B.',
            approach=r"""
**Relative cost.** Imagine everyone flies to B first; sending person `i` to A instead changes the total by `aCost - bCost`. Choose the `n`
people with the smallest (most negative) changes. Sorting by `aCost - bCost` does exactly that.

* Time: **O(n log n)** — sorting; the sum is linear.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class TwoCityScheduling {
public:
    int twoCitySchedCost(const std::vector<std::vector<int>>& costs) {
        std::vector<std::vector<int>> c = costs;
        std::stable_sort(c.begin(), c.end(), [](const std::vector<int>& x, const std::vector<int>& y) {
            return (x[0] - x[1]) < (y[0] - y[1]);
        });
        int n = std::ssize(c) / 2, total = 0;
        for (int i = 0; i < std::ssize(c); ++i) total += i < n ? c[i][0] : c[i][1];
        return total;
    }
};
""",
            trace=r"""
function run(costs) {
  const c = costs.slice().sort((x, y) => (x[0] - x[1]) - (y[0] - y[1])), n = c.length / 2; let total = 0;
  A.step('Sending a person to A instead of B changes the cost by a − b. Sort by that difference.', A.arr('people [a, b]', costs.map(x => `[${x}]`)), A.arr('sorted by a − b', c.map(x => x[0] - x[1])));
  c.forEach((x, i) => { const a = i < n; total += a ? x[0] : x[1]; A.step(`[${x}] (a − b = ${x[0] - x[1]}) goes to ${a ? 'A' : 'B'} for ${a ? x[0] : x[1]}.`, A.arr('sorted people', c.map(y => `[${y}]`), { hl: { [i]: a ? 'cur' : 'alt' } }), A.vars({ total })); });
  A.step(`Minimum total: ${total}.`, A.text('Result', total, 'ok'));
}
A.scenario('Example', '[[10,20],[30,200],[400,50],[30,20]]', () => run([[10, 20], [30, 200], [400, 50], [30, 20]]));
""",
        ),
    ],
)
