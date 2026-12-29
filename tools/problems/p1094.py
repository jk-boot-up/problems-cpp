"""1094. Car Pooling"""

PROBLEM = dict(
    num=1094,
    slug='car-pooling',
    title='Car Pooling',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
A car with `capacity` empty seats drives east only. `trips[i] = [passengers, from, to]` picks up passengers at `from` and drops them at
`to`. Return whether every trip can be served.

**Example**
```
trips = [[2,1,5],[3,3,7]], capacity = 4 → false
trips = [[2,1,5],[3,3,7]], capacity = 5 → true
```

**Constraints**
* `1 <= trips.length <= 1000`, `0 <= from < to <= 1000`
""",
    test=r"""
static CarPooling solution;

TEST(examples) {
    expectFalse(solution.carPooling({{2, 1, 5}, {3, 3, 7}}, 4));
    expectTrue(solution.carPooling({{2, 1, 5}, {3, 3, 7}}, 5));
    expectTrue(solution.carPooling({{2, 1, 5}, {3, 5, 7}}, 3));
    expectTrue(solution.carPooling({{3, 2, 7}, {3, 7, 9}, {8, 3, 9}}, 11));
}
""",
    versions=[
        dict(
            name='Count at each boarding',
            idea='The car can only become too full where somebody gets in.',
            approach=r"""
**Brute force.** For the start of each trip, add the passengers of all trips that are running at this place. A trip that ends there does not count any more.

* Time: **O(n²)** — all pairs of trips.
* Space: **O(1)**
""",
            code=r"""
class CarPooling {
public:
    bool carPooling(const std::vector<std::vector<int>>& trips, int capacity) {
        for (const std::vector<int>& now : trips) {
            int passengers = 0;
            for (const std::vector<int>& trip : trips)
                if (trip[1] <= now[1] && now[1] < trip[2]) passengers += trip[0];
            if (passengers > capacity) return false;
        }
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(T, k) {
  const N = T.map(t => `${t[0]} from ${t[1]} to ${t[2]}`); A.step('Test each place where somebody gets in.', A.arr('trips', N), A.vars({ capacity: k })); for (let i = 0; i < T.length; i++) { const x = T[i][1], R = T.map((_, j) => j).filter(j => T[j][1] <= x && x < T[j][2]), p = R.reduce((a, j) => a + T[j][0], 0); A.step(`At ${x}: ${R.map(j => T[j][0]).join(' + ')} = ${p} passengers${p > k ? ', too many' : ''}.`, A.arr('trips', N, { hl: Object.fromEntries(R.map(j => [j, p > k ? 'bad' : 'ok'])) }), A.vars({ place: x, passengers: p, capacity: k })); if (p > k) { A.step('Not possible.', A.text('Result', false, 'bad')); return; } } A.step('The car is never too full.', A.text('Result', true, 'ok'));
}
A.scenario('Too full', 'capacity 4', () => run([[2, 1, 5], [3, 3, 7]], 4));
A.scenario('Fits', 'capacity 5', () => run([[2, 1, 5], [3, 3, 7], [4, 7, 9]], 5));
""",
        ),
        dict(
            name='Heap of running trips',
            idea='Go through the trips by start and let passengers out in time.',
            approach=r"""
**Simulation.** Sort by start. Before new passengers get in, remove all trips from the heap whose end has been reached. The heap is ordered by the end, so they are on top.

* Time: **O(n log n)** — sorting, and each trip enters and leaves the heap once.
* Space: **O(n)** — sorted copy and heap.
""",
            code=r"""
class CarPooling {
public:
    bool carPooling(const std::vector<std::vector<int>>& trips, int capacity) {
        std::vector<std::vector<int>> sorted = trips;
        std::stable_sort(sorted.begin(), sorted.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        auto runningOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[2] > b[2]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(runningOrder)> running(
            runningOrder);
        int passengers = 0;
        for (const std::vector<int>& trip : sorted) {
            while (!running.empty() && running.top()[2] <= trip[1]) {
                passengers -= running.top()[0];
                running.pop();
            }
            passengers += trip[0];
            if (passengers > capacity) return false;
            running.push(trip);
        }
        return true;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(T, k) {
  T = T.slice().sort((a, b) => a[1] - b[1]); const N = T.map(t => `${t[0]} from ${t[1]} to ${t[2]}`), Q = []; let p = 0; const V = i => [A.arr('trips', N, { hl: { [i]: 'cur' } }), A.arr('running, by end', Q.map(t => `${t[0]} until ${t[2]}`), { noIdx: true }), A.vars({ passengers: p, capacity: k })]; A.step('Sort the trips by start.', V(-1)); for (let i = 0; i < T.length; i++) { const t = T[i]; Q.sort((a, b) => a[2] - b[2]); while (Q.length && Q[0][2] <= t[1]) { const e = Q.shift(); p -= e[0]; A.step(`At ${e[2]}, ${e[0]} passengers have left.`, V(i)); } p += t[0]; Q.push(t); Q.sort((a, b) => a[2] - b[2]); A.step(`At ${t[1]}, ${t[0]} get in: ${p} in the car.`, V(i)); if (p > k) { A.step('Too many.', A.text('Result', false, 'bad')); return; } } A.step('The car was never too full.', A.text('Result', true, 'ok'));
}
A.scenario('Too full', 'capacity 4', () => run([[2, 1, 5], [3, 3, 7]], 4));
A.scenario('Leaving and entering at one place', 'capacity 11', () => run([[3, 2, 7], [3, 7, 9], [8, 3, 9]], 11));
""",
        ),
        dict(
            name='Difference array sweep',
            idea='Record passenger changes at each pick-up and drop-off point, then sweep the road keeping a running load.',
            approach=r"""
**Difference array.** Add `passengers` at `from` and subtract at `to` (they leave before anyone boards there). Sweep positions `0..1000`
keeping a running sum; if it ever exceeds `capacity`, return `false`.

* Time: **O(n + L)** — `L = 1001` positions.
* Space: **O(L)** — one entry per position of the road.
""",
            code=r"""
class CarPooling {
public:
    bool carPooling(const std::vector<std::vector<int>>& trips, int capacity) {
        std::vector<int> change(1001);
        for (const std::vector<int>& t : trips) {
            change[t[1]] += t[0];
            change[t[2]] -= t[0];
        }
        int load = 0;
        for (int c : change)
            if ((load += c) > capacity) return false;
        return true;
    }
};
""",
            trace=r"""
function run(trips, cap) {
  const L = Math.max(...trips.map(t => t[2])) + 1, ch = new Array(L).fill(0);
  trips.forEach(([p, f, t]) => { ch[f] += p; ch[t] -= p; });
  A.step(`Mark +passengers at each pick-up and −passengers at each drop-off.`, A.grid('trips [n, from, to]', trips), A.arr('change at position', ch));
  let load = 0; const loads = [];
  for (let x = 0; x < L; x++) {
    load += ch[x]; loads.push(load);
    if (ch[x]) A.step(`Position ${x}: ${ch[x] > 0 ? '+' : ''}${ch[x]} → ${load} on board${load > cap ? `, more than ${cap} seats!` : '.'}`, A.arr('load', loads, { hl: { [x]: load > cap ? 'bad' : 'ok' } }), A.vars({ capacity: cap }));
    if (load > cap) { A.step('The car is over capacity.', A.text('Result', 'false', 'bad')); return; }
  }
  A.step('The load never exceeded the capacity.', A.text('Result', 'true', 'ok'));
}
A.scenario('Too full', 'capacity 4', () => run([[2, 1, 5], [3, 3, 7]], 4));
A.scenario('Fits', 'capacity 5', () => run([[2, 1, 5], [3, 3, 7]], 5));
""",
        ),
    ],
)
