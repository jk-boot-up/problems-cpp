"""815. Bus Routes"""

PROBLEM = dict(
    num=815,
    slug='bus-routes',
    title='Bus Routes',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
`routes[i]` lists the stops that bus `i` repeats forever. Starting at stop `source`, return the fewest buses you must take to reach stop `target`,
or `-1`.

**Example**
```
routes = [[1,2,7],[3,6,7]], source = 1, target = 6                          → 2
routes = [[7,12],[4,5,15],[6],[15,19],[9,12,13]], source = 15, target = 12  → -1
```

**Constraints**
* up to `500` routes, `sum(routes[i].length) <= 10^5`
""",
    test=r"""
static BusRoutes solution;

TEST(examples) {
    expectEqual(2, solution.numBusesToDestination({{1, 2, 7}, {3, 6, 7}}, 1, 6));
    expectEqual(-1, solution.numBusesToDestination({{7, 12}, {4, 5, 15}, {6}, {15, 19}, {9, 12, 13}}, 15, 12));
    expectEqual(0, solution.numBusesToDestination({{1, 2}}, 5, 5));
    expectEqual(3, solution.numBusesToDestination({{1, 2}, {2, 3}, {3, 4}}, 1, 4));
}
""",
    versions=[
        dict(
            name='Relax the cost of every stop',
            idea='Repeat: for each bus, its cheapest stop plus one bus is an upper bound for all its stops, until nothing changes.',
            approach=r"""
**Bellman–Ford style.** Keep `cost[stop]`, the fewest buses to get there. For each route, find the cheapest stop on it; every other stop on the
route costs at most one bus more. Repeat full rounds until no cost drops. There can be at most one round per bus.

* Time: **O(B · L)** — `B` rounds over all `L` route entries.
* Space: **O(L)** — a cost per stop.
""",
            code=r"""
class BusRoutes {
public:
    int numBusesToDestination(const std::vector<std::vector<int>>& routes, int source, int target) {
        int far = std::ssize(routes) + 1;
        MyHashMap<int, int> cost;
        cost[source] = 0;
        for (bool changed = true; changed;) {
            changed = false;
            for (const std::vector<int>& route : routes) {
                int best = far;
                for (int stop : route) best = std::min(best, cost.getOrDefault(stop, far));
                for (int stop : route) {
                    if (best + 1 < cost.getOrDefault(stop, far)) {
                        cost[stop] = best + 1;
                        changed = true;
                    }
                }
            }
        }
        return cost.getOrDefault(target, -1);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(routes, s, t) {
  const cost = new Map([[s, 0]]), c = x => cost.has(x) ? cost.get(x) : Infinity; let ch = true, round = 0;
  A.step(`Stop ${s} costs 0 buses. Every other stop is unknown.`, A.grid('routes', routes), A.map('buses to reach stop', cost));
  while (ch) { ch = false; round++; routes.forEach((r, b) => { const m = Math.min(...r.map(c)); let n = 0; r.forEach(x => { if (m + 1 < c(x)) { cost.set(x, m + 1); ch = true; n++; } }); A.step(`Round ${round}, bus ${b}: ${m === Infinity ? 'none of its stops is reachable yet.' : `its cheapest stop costs ${m}, so the rest cost at most ${m + 1}. ${n} improved.`}`, A.grid('routes', routes, { hl: Object.fromEntries(r.map((_, j) => [`${b},${j}`, 'cur'])) }), A.map('buses to reach stop', cost)); }); }
  const ans = cost.has(t) ? cost.get(t) : -1; A.step(`Nothing changed in the last round. Stop ${t} costs ${ans}.`, A.text('Result', ans, ans < 0 ? 'bad' : 'ok'));
}
A.scenario('Change once', '1 → 6', () => run([[1, 2, 7], [3, 6, 7]], 1, 6));
A.scenario('Listed in the wrong order', '1 → 4', () => run([[3, 4], [2, 3], [1, 2]], 1, 4));
""",
        ),
        dict(
            name='BFS over buses',
            idea='Search level by level over buses instead of stops: each level is one more bus boarded.',
            approach=r"""
**Each bus once.** Map every stop to the buses that serve it. From the current stops, board every bus not used yet and add all of its new stops to
the next level. The level at which `target` appears is the number of buses. Marking buses and stops as seen means each route is read once.

* Time: **O(L)** — `L` is the total length of all routes.
* Space: **O(L)** — the stop-to-bus map.
""",
            code=r"""
class BusRoutes {
public:
    int numBusesToDestination(const std::vector<std::vector<int>>& routes, int source, int target) {
        if (source == target) return 0;
        MyHashMap<int, std::vector<int>> busesAt;
        for (int b = 0; b < std::ssize(routes); ++b)
            for (int stop : routes[b]) busesAt[stop].push_back(b);
        std::vector<bool> used(routes.size());
        MyHashSet<int> seen;
        std::queue<int> queue;
        queue.push(source);
        seen.insert(source);
        for (int buses = 1; !queue.empty(); ++buses) {
            for (int k = std::ssize(queue); k > 0; --k) {
                for (int b : busesAt.getOrDefault(takeFront(queue), {})) {
                    if (used[b]) continue;
                    used[b] = true;
                    for (int stop : routes[b]) {
                        if (stop == target) return buses;
                        if (seen.insert(stop)) queue.push(stop);
                    }
                }
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(routes, s, t) {
  const used = new Set(), seen = new Set([s]); let level = [s], buses = 0; const G = hl => A.grid('routes (one bus per row)', routes, { hl });
  A.step(`Start at stop ${s}. Which buses can reach stop ${t}?`, G({}), A.arr('stops reached', level, { noIdx: true }));
  while (level.length) {
    buses++; const next = [], hl = {}; let hit = false, on = [];
    for (const x of level) routes.forEach((r, b) => { if (!used.has(b) && r.includes(x)) { used.add(b); on.push(b); r.forEach((y, j) => { hl[`${b},${j}`] = y === t ? 'ok' : 'cur'; if (y === t) hit = true; if (!seen.has(y)) { seen.add(y); next.push(y); } }); } });
    if (!on.length) { A.step('No unused bus stops here.', G({}), A.arr('used buses', [...used], { noIdx: true })); break; }
    A.step(`Bus number ${buses}: board bus ${on.join(' or ')}. New stops: ${next.join(', ') || 'none'}.`, G(hl), A.arr('stops reached', [...seen], { noIdx: true }));
    if (hit) { A.step(`Stop ${t} is on board bus ${buses} of the trip.`, A.text('Result', buses, 'ok')); return; }
    level = next;
  }
  A.step(`Stop ${t} cannot be reached.`, A.text('Result', -1, 'bad'));
}
A.scenario('Change once', '1 → 6', () => run([[1, 2, 7], [3, 6, 7]], 1, 6));
A.scenario('Unreachable', '15 → 12', () => run([[7, 12], [4, 5, 15], [6], [15, 19], [9, 12, 13]], 15, 12));
""",
        ),
    ],
)
