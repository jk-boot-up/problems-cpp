"""853. Car Fleet"""

PROBLEM = dict(
    num=853,
    slug='car-fleet',
    title='Car Fleet',
    diff='Medium',
    topic='Stack',
    spec=r"""
Cars on a one-lane road drive toward `target`. Car `i` starts at `position[i]` with speed `speed[i]`. A faster car that catches a slower
one slows down and they move together as a **fleet**. Return the number of fleets that reach the target.

**Example**
```
target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3] → 3
```

**Constraints**
* `1 <= n <= 10^5`; positions are distinct and `< target`.
""",
    test=r"""
static CarFleet solution;

TEST(examples) {
    expectEqual(3, solution.carFleet(12, {10, 8, 0, 5, 3}, {2, 4, 1, 1, 3}));
    expectEqual(1, solution.carFleet(10, {3}, {3}));
    expectEqual(1, solution.carFleet(100, {0, 2, 4}, {4, 2, 1}));
}
""",
    versions=[
        dict(
            name='Count slower cars ahead',
            idea='A car leads its own fleet if no car in front needs at least as long.',
            approach=r"""
**Brute force.** Compute the arrival time without traffic. A car joins another fleet exactly if some car further ahead needs the same time or longer. Count the cars for which this is not true. To avoid rounding, compare the times with a cross product.

* Time: **O(n²)** — all pairs of cars.
* Space: **O(1)**
""",
            code=r"""
class CarFleet {
public:
    int carFleet(int target, const std::vector<int>& position, const std::vector<int>& speed) {
        int fleets = 0;
        for (int i = 0; i < std::ssize(position); ++i) {
            bool leads = true;
            for (int j = 0; j < std::ssize(position) && leads; ++j) {
                bool ahead = position[j] > position[i];
                bool slower = static_cast<long long>(target - position[j]) * speed[i] >=
                              static_cast<long long>(target - position[i]) * speed[j];
                if (ahead && slower) leads = false;
            }
            if (leads) ++fleets;
        }
        return fleets;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(t, P, S) {
  const T = P.map((p, i) => (t - p) / S[i]), L = P.map((p, i) => `at ${p}: ${+T[i].toFixed(2)} h`); let c = 0; A.step('Compute the time each car needs alone.', A.arr('position', P), A.arr('speed', S), A.arr('time alone', L)); P.forEach((p, i) => { const j = P.findIndex((q, k) => q > p && T[k] >= T[i]), o = j < 0; if (o) c++; A.step(o ? `The car at ${p} catches nobody${P.some(q => q > p) ? '' : ', it is in front'}: it leads a fleet.` : `The car at ${p} catches the one from ${P[j]}, which needs ${+T[j].toFixed(2)}.`, A.arr('time alone', L, { hl: { [i]: o ? 'ok' : 'bad', ...(o ? {} : { [j]: 'sel' }) } }), A.vars({ fleets: c })); }); A.step(`${c} fleet${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Five cars', 'target 12', () => run(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]));
A.scenario('All in one fleet', 'target 100', () => run(100, [0, 2, 4], [4, 2, 1]));
""",
        ),
        dict(
            name='Sort by position, compare arrival times',
            idea='Sort cars from closest to the target; a car that would arrive no later than the fleet ahead joins it.',
            approach=r"""
**Arrival times.** Sort cars by position, closest to the target first. Each car's solo arrival time is `(target - position) / speed`. Walk
from the front: if a car's time is greater than the current fleet's time, it can never catch up and starts a new fleet; otherwise it joins.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted order.
""",
            code=r"""
class CarFleet {
public:
    int carFleet(int target, const std::vector<int>& position, const std::vector<int>& speed) {
        int n = std::ssize(position);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return position[b] < position[a]; });
        int fleets = 0;
        double slowest = 0;
        for (int i : order) {
            double time = static_cast<double>(target - position[i]) / speed[i];
            if (time > slowest) {
                ++fleets;
                slowest = time;
            }
        }
        return fleets;
    }
};
""",
            trace=r"""
function run(target, pos, spd) {
  const order = pos.map((_, i) => i).sort((a, b) => pos[b] - pos[a]);
  const times = order.map(i => (target - pos[i]) / spd[i]);
  A.step('Sort cars from closest to the target. Each car’s solo arrival time is distance ÷ speed.', A.arr('positions (closest first)', order.map(i => pos[i])), A.arr('arrival time', times.map(t => +t.toFixed(2))));
  let fleets = 0, slow = 0;
  times.forEach((t, k) => {
    const lead = t > slow;
    if (lead) { fleets++; slow = t; }
    A.step(lead ? `Car at ${pos[order[k]]} arrives at ${+t.toFixed(2)}, later than the fleet ahead (${k ? '' : 'none'}${k ? +slow.toFixed(2) : ''}). It leads a new fleet.` : `Car at ${pos[order[k]]} would arrive at ${+t.toFixed(2)}, before the fleet ahead at ${+slow.toFixed(2)}, so it catches up and joins.`, A.arr('arrival time', times.map(x => +x.toFixed(2)), { hl: { [k]: lead ? 'ok' : 'sel' } }), A.vars({ fleets }));
  });
  A.step(`${fleets} fleets reach the target.`, A.text('Result', fleets, 'ok'));
}
A.scenario('Five cars', 'target = 12', () => run(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]));
""",
        ),
    ],
)
