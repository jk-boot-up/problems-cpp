"""1834. Single-Threaded CPU"""

PROBLEM = dict(
    num=1834,
    slug='single-threaded-cpu',
    title='Single-Threaded CPU',
    diff='Medium',
    topic='Heap',
    spec=r"""
`tasks[i] = [enqueueTime, processingTime]`. An idle CPU takes the available task with the shortest processing time (lowest index on ties) and finishes it without a break. Return the processing order.

**Example**
```
[[1,2],[2,4],[3,2],[4,1]]          → [0,2,3,1]
[[7,10],[7,12],[7,5],[7,4],[7,2]]  → [4,3,2,0,1]
```

**Constraints**
* `1 <= n <= 10^5`, times up to `10^9`
""",
    test=r"""
static SingleThreadedCpu solution;

TEST(examples) {
    expectEqual({0, 2, 3, 1}, solution.getOrder({{1, 2}, {2, 4}, {3, 2}, {4, 1}}));
    expectEqual({4, 3, 2, 0, 1}, solution.getOrder({{7, 10}, {7, 12}, {7, 5}, {7, 4}, {7, 2}}));
    expectEqual({1, 0}, solution.getOrder({{20, 1}, {1, 2}}));
}
""",
    versions=[
        dict(
            name='Scan all tasks each time',
            idea='For each free moment, look through all open tasks for the best one.',
            approach=r"""
**Simulation without a heap.** Among the unfinished tasks that have arrived, choose the shortest. If there is none, jump to the earliest arrival.

* Time: **O(n²)** — up to two scans per task.
* Space: **O(n)** — marks and the result.
""",
            code=r"""
class SingleThreadedCpu {
public:
    std::vector<int> getOrder(const std::vector<std::vector<int>>& tasks) {
        int n = std::ssize(tasks);
        std::vector<int> order(n);
        std::vector<bool> done(n);
        long long time = 0;
        for (int k = 0; k < n;) {
            int best = -1, earliest = INT_MAX;
            for (int i = 0; i < n; ++i) {
                if (done[i]) continue;
                earliest = std::min(earliest, tasks[i][0]);
                if (tasks[i][0] <= time && (best < 0 || tasks[i][1] < tasks[best][1])) best = i;
            }
            if (best < 0) {
                time = earliest;
                continue;
            }
            done[best] = true;
            order[k++] = best;
            time += tasks[best][1];
        }
        return order;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(T) {
  const D = {}, o = [], L = T.map((t, i) => `task ${i}: from ${t[0]}, takes ${t[1]}`); let t = 0; A.step('Scan all tasks whenever the CPU is free.', A.arr('tasks', L, { noIdx: true }), A.vars({ time: 0 })); while (o.length < T.length) { let b = -1, e = Infinity; const hl = {}; T.forEach((x, i) => { if (D[i]) { hl[i] = 'sel'; return; } e = Math.min(e, x[0]); if (x[0] <= t) { hl[i] = 'cur'; if (b < 0 || x[1] < T[b][1]) b = i; } }); if (b < 0) { t = e; A.step(`Nothing is available: jump to ${t}.`, A.arr('tasks', L, { noIdx: true, hl }), A.vars({ time: t })); continue; } hl[b] = 'ok'; D[b] = 1; o.push(b); t += T[b][1]; A.step(`The shortest available is task ${b}: it runs until ${t}.`, A.arr('tasks', L, { noIdx: true, hl }), A.vars({ time: t })); } A.step('All tasks are done.', A.arr('Result', o));
}
A.scenario('Tasks arrive one by one', '4 tasks', () => run([[1, 2], [2, 4], [3, 2], [4, 1]]));
""",
        ),
        dict(
            name='Sort by arrival, heap by duration',
            idea='Tasks enter a heap when they arrive; the CPU always takes the shortest one.',
            approach=r"""
**Two orders.** Sort the indices by arrival. At the current time, move all arrived tasks into a heap ordered by duration and index. If the heap is empty, jump to the next arrival. Otherwise run the top task and advance the time (as `long long`).

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.
""",
            code=r"""
class SingleThreadedCpu {
public:
    std::vector<int> getOrder(const std::vector<std::vector<int>>& tasks) {
        int n = std::ssize(tasks), next = 0;
        std::vector<int> byArrival(n);
        for (int i = 0; i < n; ++i) byArrival[i] = i;
        std::stable_sort(byArrival.begin(), byArrival.end(), [&](int a, int b) { return tasks[a][0] < tasks[b][0]; });
        auto readyOrder = [&](int a, int b) { return tasks[a][1] != tasks[b][1] ? tasks[a][1] > tasks[b][1] : a > b; };
        std::priority_queue<int, std::vector<int>, decltype(readyOrder)> ready(readyOrder);
        std::vector<int> order(n);
        long long time = 0;
        for (int done = 0; done < n;) {
            while (next < n && tasks[byArrival[next]][0] <= time) ready.push(byArrival[next++]);
            if (ready.empty()) {
                time = tasks[byArrival[next]][0];
                continue;
            }
            int task = ready.top();
            ready.pop();
            order[done++] = task;
            time += tasks[task][1];
        }
        return order;
    }
};
""",
            trace=r"""
function run(T) {
  const n = T.length, B = [...Array(n).keys()].sort((a, b) => T[a][0] - T[b][0] || a - b), L = T.map((t, i) => `task ${i}: from ${t[0]}, takes ${t[1]}`), o = []; let q = [], t = 0, k = 0; const V = h => [A.arr('tasks', L, { noIdx: true, hl: { ...Object.fromEntries(o.map(i => [i, 'sel'])), ...h } }), A.arr('ready, shortest first', q.map(i => `task ${i} (${T[i][1]})`), { noIdx: true }), A.vars({ time: t })]; A.step('Nothing is running yet.', V({})); while (o.length < n) { const nw = []; while (k < n && T[B[k]][0] <= t) nw.push(B[k++]); q.push(...nw); q.sort((a, b) => T[a][1] - T[b][1] || a - b); if (!q.length) { t = T[B[k]][0]; A.step(`Idle: jump to time ${t}.`, V({})); continue; } if (nw.length) A.step(`Arrived by time ${t}: ${nw.map(i => `task ${i}`).join(', ')}.`, V(Object.fromEntries(nw.map(i => [i, 'cur'])))); const x = q.shift(); o.push(x); t += T[x][1]; A.step(`Run task ${x} until ${t}.`, V({ [x]: 'ok' })); } A.step('All tasks are done.', A.arr('Result', o));
}
A.scenario('Tasks arrive one by one', '4 tasks', () => run([[1, 2], [2, 4], [3, 2], [4, 1]]));
A.scenario('Idle time in between', '3 tasks', () => run([[1, 2], [9, 5], [9, 3]]));
""",
        ),
    ],
)
