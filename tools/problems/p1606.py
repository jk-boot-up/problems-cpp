"""1606. Find Servers That Handled Most Number of Requests"""

PROBLEM = dict(
    num=1606,
    slug='find-servers-that-handled-most-number-of-requests',
    title='Find Servers That Handled Most Number of Requests',
    diff='Hard',
    topic='Heap',
    spec=r"""
Request `i` arrives at `arrival[i]` and takes `load[i]`. It goes to server `i % k` if this one is free, otherwise to the next free one in circular order; if all are busy, it is dropped. Return all servers that handled the most requests, in any order.

**Example**
```
k = 3, arrival = [1,2,3,4,5], load = [5,2,3,3,3] → [1]
k = 3, arrival = [1,2,3], load = [10,12,11]      → [0,1,2]
```

**Constraints**
* up to `10^5` servers and requests, arrival strictly increasing
""",
    test=r"""
static BusiestServers solution;

TEST(examples) {
    expectEqual({1}, solution.busiestServers(3, {1, 2, 3, 4, 5}, {5, 2, 3, 3, 3}));
    expectEqual({0}, solution.busiestServers(3, {1, 2, 3, 4}, {1, 2, 1, 2}));
    expectEqual({0, 1, 2}, solution.busiestServers(3, {1, 2, 3}, {10, 12, 11}));
    expectEqual({1}, solution.busiestServers(3, {1, 2, 3, 4, 8, 9, 10}, {5, 2, 10, 3, 1, 2, 2}));
}
""",
    versions=[
        dict(
            name='Ask one server after another',
            idea='Store when each server becomes free and walk around the circle.',
            approach=r"""
**Simulation.** One array holds the end times. For each request, look at up to `k` servers.

* Time: **O(n · k)** — in the worst case, all servers are asked for every request.
* Space: **O(k)** — end times and counters.
""",
            code=r"""
class BusiestServers {
public:
    std::vector<int> busiestServers(int k, const std::vector<int>& arrival, const std::vector<int>& load) {
        std::vector<int> freeAt(k);
        std::vector<int> handled(k);
        int most = 0;
        for (int i = 0; i < std::ssize(arrival); ++i) {
            for (int step = 0; step < k; ++step) {
                int s = (i + step) % k;
                if (freeAt[s] > arrival[i]) continue;
                freeAt[s] = arrival[i] + load[i];
                most = std::max(most, ++handled[s]);
                break;
            }
        }
        std::vector<int> out;
        for (int s = 0; s < k; ++s)
            if (handled[s] == most) out.push_back(s);
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(k, a, l) {
  const F = new Array(k).fill(0), H = new Array(k).fill(0); A.step('All servers are free from the beginning.', A.arr('free at', F), A.arr('handled', H)); a.forEach((t, i) => { const h = {}; let s = -1; for (let q = 0; q < k; q++) { const x = (i + q) % k; if (F[x] <= t) { s = x; break; } h[x] = 'bad'; } if (s >= 0) { F[s] = t + l[i]; H[s]++; h[s] = 'ok'; } A.step(`Time ${t}, request ${i}: ${s < 0 ? 'nobody is free, dropped' : `server ${s} takes it until ${F[s]}`}.`, A.arr('free at', F, { hl: h }), A.arr('handled', H, { hl: s < 0 ? {} : { [s]: 'cur' } })); }); const m = Math.max(...H), o = H.flatMap((x, i) => (x === m ? [i] : [])); A.step('Busiest servers.', A.arr('handled', H, { hl: Object.fromEntries(o.map(i => [i, 'ok'])) }), A.arr('Result', o, { noIdx: true }));
}
A.scenario('One request is dropped', '3 servers', () => run(3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3]));
""",
        ),
        dict(
            name='Sorted set and heap',
            idea='A heap releases finished servers; a sorted set finds the next free one in the circle.',
            approach=r"""
**Two structures.** Busy servers lie in a heap by their end time. Before each request, all servers that have finished return to the sorted set of free ones. There, `lower_bound(i % k)` is the next free server; if there is none, the circle continues with the smallest.

* Time: **O((n + k) log k)** — every request moves one server between the two structures.
* Space: **O(k)** — each server is in one of them.
""",
            code=r"""
class BusiestServers {
public:
    std::vector<int> busiestServers(int k, const std::vector<int>& arrival, const std::vector<int>& load) {
        std::set<int> free;
        for (int s = 0; s < k; ++s) free.insert(s);
        using Job = std::pair<int, int>;  // end time, server
        std::priority_queue<Job, std::vector<Job>, std::greater<>> busy;
        std::vector<int> handled(k);
        int most = 0;
        for (int i = 0; i < std::ssize(arrival); ++i) {
            while (!busy.empty() && busy.top().first <= arrival[i]) {
                free.insert(busy.top().second);
                busy.pop();
            }
            if (free.empty()) continue;
            auto at = free.lower_bound(i % k);
            if (at == free.end()) at = free.begin();  // wrap around
            int server = *at;
            free.erase(at);
            busy.emplace(arrival[i] + load[i], server);
            most = std::max(most, ++handled[server]);
        }
        std::vector<int> out;
        for (int s = 0; s < k; ++s) {
            if (handled[s] == most) out.push_back(s);
        }
        return out;
    }
};
""",
            trace=r"""
function run(k, a, l) {
  const F = new Set([...Array(k).keys()]), H = new Array(k).fill(0); let B = []; const V = h => [A.arr('free', [...F].sort((x, y) => x - y), { noIdx: true }), A.arr('busy: end, server', B.map(b => `${b[0]}, ${b[1]}`), { noIdx: true }), A.arr('handled', H, { hl: h })]; A.step('All servers are free.', V({})); a.forEach((t, i) => { B.sort((x, y) => x[0] - y[0]); const R = []; while (B.length && B[0][0] <= t) { const b = B.shift(); F.add(b[1]); R.push(b[1]); } const r = R.length ? `Time ${t}: server${R.length > 1 ? 's' : ''} ${R.join(', ')} finished. ` : `Time ${t}: `; if (!F.size) { A.step(`${r}All servers are busy, request ${i} is dropped.`, V({})); return; } const f = [...F].sort((x, y) => x - y), w = i % k, s = f.find(x => x >= w) ?? f[0]; F.delete(s); B.push([t + l[i], s]); B.sort((x, y) => x[0] - y[0]); H[s]++; A.step(`${r}Request ${i} wants server ${w}${s === w ? '' : ` and gets ${s}`}, busy until ${t + l[i]}.`, V({ [s]: 'cur' })); }); const m = Math.max(...H), o = H.flatMap((x, i) => (x === m ? [i] : [])); A.step(`At most ${m} request${m > 1 ? 's' : ''} per server.`, A.arr('handled', H, { hl: Object.fromEntries(o.map(i => [i, 'ok'])) })); A.step('Busiest servers.', A.arr('Result', o, { noIdx: true }));
}
A.scenario('One request is dropped', '3 servers', () => run(3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3]));
A.scenario('Taking the next free server', '3 servers', () => run(3, [1, 2, 3, 4, 8, 9, 10], [5, 2, 10, 3, 1, 2, 2]));
""",
        ),
    ],
)
