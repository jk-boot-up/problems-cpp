"""1011. Capacity To Ship Packages Within D Days"""

PROBLEM = dict(
    num=1011,
    slug='capacity-to-ship-packages-within-d-days',
    title='Capacity To Ship Packages Within D Days',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Packages with the given `weights` are loaded in order onto a ship that sails once a day. Return the smallest ship capacity that delivers all of
them within `days` days.

**Example**
```
weights = [1,2,3,4,5,6,7,8,9,10], days = 5 → 15
weights = [3,2,2,4,1,4],          days = 3 → 6
weights = [1,2,3,1,1],            days = 4 → 3
```

**Constraints**
* `1 <= days <= weights.length <= 5 * 10^4`, `1 <= weights[i] <= 500`
""",
    test=r"""
static ShipWithinDays solution;

TEST(examples) {
    expectEqual(15, solution.shipWithinDays({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 5));
    expectEqual(6, solution.shipWithinDays({3, 2, 2, 4, 1, 4}, 3));
    expectEqual(3, solution.shipWithinDays({1, 2, 3, 1, 1}, 4));
    expectEqual(9, solution.shipWithinDays({9}, 1));
}
""",
    versions=[
        dict(
            name='Try every capacity',
            idea='Start at the heaviest package and raise the capacity by one until the greedy loading fits in time.',
            approach=r"""
**Linear search.** Simulate the greedy loading for capacity `max(weights)`, then one more, and so on, stopping at the first success.

* Time: **O(n · S)** — up to `S` capacities, one pass each.
* Space: **O(1)**
""",
            code=r"""
class ShipWithinDays {
public:
    int shipWithinDays(const std::vector<int>& weights, int days) {
        int capacity = 0;
        for (int w : weights) capacity = std::max(capacity, w);
        while (true) {
            int used = 1, load = 0;
            for (int w : weights) {
                if (load + w > capacity) {
                    ++used;
                    load = 0;
                }
                load += w;
            }
            if (used <= days) return capacity;
            ++capacity;
        }
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(w, days) {
  let c = Math.max(...w); A.step(`Start at the heaviest package, ${c}. Raise it until ${days} days are enough.`, A.arr('weights', w));
  for (; ; c++) { let d = 1, load = 0; for (const x of w) { if (load + x > c) { d++; load = 0; } load += x; } A.step(`Capacity ${c} needs ${d} days${d <= days ? ': fast enough!' : ', too slow.'}`, A.arr('weights', w), A.vars({ capacity: c, 'days needed': d })); if (d <= days) break; }
  A.step(`The answer is ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Six packages', '3 days', () => run([3, 2, 2, 4, 1, 4], 3));
A.scenario('Ten packages', '5 days', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5));
""",
        ),
        dict(
            name='Binary search on the capacity',
            idea='If a capacity works, every larger one works too, so binary search for the smallest that ships everything in time.',
            approach=r"""
**Search the answer.** The capacity must be at least the heaviest package and never needs to exceed the total weight. For a guess, load greedily:
start a new day whenever the next package does not fit. If that takes at most `days` days, try smaller; otherwise try larger.

* Time: **O(n log S)** — `S` is the total weight; one pass per guess.
* Space: **O(1)**
""",
            code=r"""
class ShipWithinDays {
public:
    int shipWithinDays(const std::vector<int>& weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) {
            lo = std::max(lo, w);
            hi += w;
        }
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (daysNeeded(weights, mid) <= days) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    int daysNeeded(const std::vector<int>& weights, int capacity) {
        int days = 1, load = 0;
        for (int w : weights) {
            if (load + w > capacity) {
                ++days;
                load = 0;
            }
            load += w;
        }
        return days;
    }
};
""",
            trace=r"""
function run(w, days) {
  let lo = Math.max(...w), hi = w.reduce((a, b) => a + b);
  A.step(`The capacity is between ${lo} (heaviest package) and ${hi} (everything at once).`, A.arr('weights', w), A.vars({ lo, hi, days }));
  while (lo < hi) {
    const m = (lo + hi) >> 1; let d = 1, load = 0; const day = w.map(x => { if (load + x > m) { d++; load = 0; } load += x; return d; }), ok = d <= days;
    A.step(`Try ${m}: loading in order takes ${d} days. ${ok ? 'Fast enough, try smaller.' : 'Too slow, go bigger.'}`, A.arr('weights', w, { hl: Object.fromEntries(day.map((x, i) => [i, ['cur', 'sel', 'alt'][x % 3]])) }), A.arr('day', day, { noIdx: true }), A.vars({ lo, hi, mid: m, 'days needed': d }));
    if (ok) hi = m; else lo = m + 1;
  }
  A.step(`The smallest working capacity is ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Ten packages', '5 days', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5));
A.scenario('Six packages', '3 days', () => run([3, 2, 2, 4, 1, 4], 3));
""",
        ),
    ],
)
