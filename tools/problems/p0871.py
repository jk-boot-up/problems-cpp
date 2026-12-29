"""871. Minimum Number of Refueling Stops"""

PROBLEM = dict(
    num=871,
    slug='minimum-number-of-refueling-stops',
    title='Minimum Number of Refueling Stops',
    diff='Hard',
    topic='Heap',
    spec=r"""
A car starts with `startFuel` litres and uses one per mile. Station `[position, fuel]` lies on the way; a stop takes all its fuel. Return the fewest stops needed to reach `target` miles, or -1.

**Example**
```
target = 100, startFuel = 10, [[10,60],[20,30],[30,30],[60,40]] → 2
target = 100, startFuel = 1,  [[10,100]]                        → -1
target = 1,   startFuel = 1,  []                                → 0
```

**Constraints**
* up to 500 stations, sorted by position
""",
    test=r"""
static RefuelingStops solution;

TEST(examples) {
    expectEqual(0, solution.minRefuelStops(1, 1, {}));
    expectEqual(-1, solution.minRefuelStops(100, 1, {{10, 100}}));
    expectEqual(2, solution.minRefuelStops(100, 10, {{10, 60}, {20, 30}, {30, 30}, {60, 40}}));
    expectEqual(-1, solution.minRefuelStops(1000, 83,
                                            {{25, 27},
                                             {36, 187},
                                             {140, 186},
                                             {378, 6},
                                             {492, 202},
                                             {517, 89},
                                             {579, 234},
                                             {673, 86},
                                             {808, 53},
                                             {954, 49}}));
}
""",
    versions=[
        dict(
            name='DP over the number of stops',
            idea='far[k] is the farthest mile that can be reached with k stops.',
            approach=r"""
**Farthest reach.** Handle stations from left to right. If `far[k]` reaches the station, one more stop gives `far[k + 1] = max(far[k + 1], far[k] + fuel)`. Go through `k` downwards so each station is used once. The smallest `k` with `far[k] >= target` is the answer.

* Time: **O(n²)** — each station with each number of stops.
* Space: **O(n)** — the table.
""",
            code=r"""
class RefuelingStops {
public:
    int minRefuelStops(int target, int startFuel, const std::vector<std::vector<int>>& stations) {
        int n = std::ssize(stations);
        std::vector<long long> far(n + 1);
        far[0] = startFuel;
        for (int i = 0; i < n; ++i)
            for (int k = i; k >= 0; --k)
                if (far[k] >= stations[i][0]) far[k + 1] = std::max(far[k + 1], far[k] + stations[i][1]);
        for (int k = 0; k <= n; ++k)
            if (far[k] >= target) return k;
        return -1;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(T, f, S) {
  const d = [f, ...S.map(() => 0)]; A.step('far[k] is the farthest mile with k stops.', A.arr('far', d)); S.forEach(([p, x], i) => { const hl = {}; for (let k = i; k >= 0; k--) if (d[k] >= p && d[k] + x > d[k + 1]) { d[k + 1] = d[k] + x; hl[k + 1] = 'ok'; } A.step(`Station at ${p} with ${x} litres${Object.keys(hl).length ? ' improves the green entries' : ' improves nothing'}.`, A.arr('stations (mile: fuel)', S.map(s => `${s[0]}: ${s[1]}`), { hl: { [i]: 'cur' } }), A.arr('far', d, { hl })); });
  const r = d.findIndex(x => x >= T); A.step(r < 0 ? `No entry reaches ${T}.` : `far[${r}] = ${d[r]} is the first to reach ${T}.`, A.arr('far', d, { hl: { [r]: 'ok' } }), A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Two stops', 'target 100, 10 litres', () => run(100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]]));
""",
        ),
        dict(
            name='Refuel in hindsight',
            idea='Drive on until the tank is empty, then use the biggest station already passed.',
            approach=r"""
**Decide later.** Put the fuel of every station passed into a max-heap without counting a stop. When the fuel does not reach the next station (or the target), take the largest amount from the heap: that is one stop. If the heap is empty, the car is
stranded.

* Time: **O(n log n)** — each station enters and leaves the heap once.
* Space: **O(n)** — the heap.
""",
            code=r"""
class RefuelingStops {
public:
    int minRefuelStops(int target, int startFuel, const std::vector<std::vector<int>>& stations) {
        std::priority_queue<int> passed;
        long long reach = startFuel;
        int stops = 0, i = 0;
        while (reach < target) {
            while (i < std::ssize(stations) && stations[i][0] <= reach) passed.push(stations[i++][1]);
            if (passed.empty()) return -1;
            reach += passed.top();
            passed.pop();
            ++stops;
        }
        return stops;
    }
};
""",
            trace=r"""
function run(T, f, S) {
  const L = S.map(s => `${s[0]}: ${s[1]}`), h = []; let r = f, i = 0, n = 0; A.step(`With ${f} litres the car gets to mile ${f}.`, A.arr('stations (mile: fuel)', L), A.vars({ reach: r, target: T, stops: n }));
  while (r < T) { const o = i; while (i < S.length && S[i][0] <= r) h.push(S[i++][1]); h.sort((a, b) => b - a); A.step(i > o ? `Stations up to mile ${r} can be used later: ${h.join(', ')}.` : `No new station within ${r} miles.`, A.arr('stations (mile: fuel)', L, { hl: Object.fromEntries(S.map((_, k) => [k, k < i ? 'sel' : ''])) }), A.arr('usable fuel', h, { noIdx: true })); if (!h.length) { A.step('Nothing to refuel with: stranded.', A.text('Result', -1, 'bad')); return; } const x = h.shift(); r += x; n++; A.step(`Stop where there were ${x} litres. The reach grows to ${r}.`, A.arr('usable fuel', h, { noIdx: true }), A.vars({ reach: r, target: T, stops: n })); }
  A.step(`The target is reached with ${n} stops.`, A.text('Result', n, 'ok'));
}
A.scenario('Two stops', 'target 100, 10 litres', () => run(100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]]));
A.scenario('Stranded', 'target 100, 20 litres', () => run(100, 20, [[10, 15], [20, 10], [70, 90]]));
""",
        ),
    ],
)
