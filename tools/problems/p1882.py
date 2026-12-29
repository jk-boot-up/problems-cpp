"""1882. Process Tasks Using Servers"""

PROBLEM = dict(
    num=1882,
    slug='process-tasks-using-servers',
    title='Process Tasks Using Servers',
    diff='Medium',
    topic='Heap',
    spec=r"""
Task `j` arrives at second `j` and takes `tasks[j]` seconds. The first waiting task goes to the free server with the smallest weight (then the smallest index); if none is free, it waits. Return the server for each task.

**Example**
```
servers = [3,3,2], tasks = [1,2,3,2,1,2]       → [2,2,0,2,1,2]
servers = [5,1,4,3,2], tasks = [2,1,2,4,5,2,1] → [1,4,1,4,1,3,2]
```

**Constraints**
* up to `2 * 10^5` servers and tasks
""",
    test=r"""
static ProcessTasks solution;

TEST(examples) {
    expectEqual({2, 2, 0, 2, 1, 2}, solution.assignTasks({3, 3, 2}, {1, 2, 3, 2, 1, 2}));
    expectEqual({1, 4, 1, 4, 1, 3, 2}, solution.assignTasks({5, 1, 4, 3, 2}, {2, 1, 2, 4, 5, 2, 1}));
    expectEqual({0, 0, 0}, solution.assignTasks({7}, {5, 5, 5}));
}
""",
    versions=[
        dict(
            name='Look at all servers',
            idea='Store when each server becomes free and scan them for every task.',
            approach=r"""
**One array.** Among the servers that are free at the current time, take the lightest. If there is none, move the time to the earliest finish and scan again.

* Time: **O(n · m)** — all servers for each task.
* Space: **O(n)** — one time per server.
""",
            code=r"""
class ProcessTasks {
public:
    std::vector<int> assignTasks(const std::vector<int>& servers, const std::vector<int>& tasks) {
        int n = std::ssize(servers);
        std::vector<long long> freeAt(n);
        std::vector<int> answer(tasks.size());
        long long time = 0;
        for (int j = 0; j < std::ssize(tasks); ++j) {
            long long earliest = LLONG_MAX;
            for (long long f : freeAt) earliest = std::min(earliest, f);
            time = std::max(std::max<long long>(time, j), earliest);
            int best = -1;
            for (int i = 0; i < n; ++i)
                if (freeAt[i] <= time && (best < 0 || servers[i] < servers[best])) best = i;
            answer[j] = best;
            freeAt[best] = time + tasks[j];
        }
        return answer;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(S, T) {
  const F = S.map(() => 0), R = T.map(() => ''); let t = 0; A.step('Every server is free from time 0.', A.arr('weight', S), A.arr('free at', F), A.arr('tasks', T)); T.forEach((d, j) => { const e = Math.min(...F), w = e > Math.max(t, j); t = Math.max(t, j, e); const o = F.map(f => f <= t); let b = -1; S.forEach((x, i) => { if (o[i] && (b < 0 || x < S[b])) b = i; }); R[j] = b; const P = F.slice(); F[b] = t + d; A.step(`Task ${j} at time ${t}${w ? ' after waiting' : ''}: ${o.filter(Boolean).length} free, server ${b} is the lightest.`, A.arr('weight', S, { hl: Object.fromEntries(o.map((x, i) => [i, i === b ? 'ok' : x ? 'sel' : 'bad'])) }), A.arr('free at (before)', P), A.arr('answer', R, { hl: { [j]: 'ok' } })); }); A.step('All tasks are assigned.', A.arr('Result', R));
}
A.scenario('Three servers', '6 tasks', () => run([3, 3, 2], [1, 2, 3, 2, 1, 2]));
""",
        ),
        dict(
            name='Two heaps',
            idea='One heap holds the free servers by weight, the other the busy ones by their finishing time.',
            approach=r"""
**Move the clock.** For task `j`, the time is at least `j`. If no server is free, jump to the moment when the first busy one finishes. Then all servers that are done by now go back to the free heap, and the best free one takes the task.

* Time: **O((n + m) log n)** — each task moves one server between the heaps.
* Space: **O(n)** — both heaps together.
""",
            code=r"""
class ProcessTasks {
public:
    std::vector<int> assignTasks(const std::vector<int>& servers, const std::vector<int>& tasks) {
        // weight, index
        auto freeOrder = [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] > b[1];
        };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(freeOrder)> free(freeOrder);
        // finish, index
        auto busyOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(busyOrder)> busy(
            busyOrder);
        for (int i = 0; i < std::ssize(servers); ++i) free.push({servers[i], i});
        std::vector<int> answer(tasks.size());
        long long time = 0;
        for (int j = 0; j < std::ssize(tasks); ++j) {
            time = std::max<long long>(time, j);
            if (free.empty()) time = std::max(time, busy.top()[0]);
            while (!busy.empty() && busy.top()[0] <= time) {
                int i = static_cast<int>(busy.top()[1]);
                busy.pop();
                free.push({servers[i], i});
            }
            answer[j] = free.top()[1];
            free.pop();
            busy.push({time + tasks[j], answer[j]});
        }
        return answer;
    }
};
""",
            trace=r"""
function run(S, T) {
  let F = S.map((_, i) => i), B = [], t = 0; const R = T.map(() => ''), W = () => { F.sort((a, b) => S[a] - S[b] || a - b); B.sort((a, b) => a[0] - b[0]); }, V = h => [A.arr('free (server: weight)', F.map(i => `${i}: ${S[i]}`), { noIdx: true, hl: h }), A.arr('busy (server until)', B.map(b => `${b[1]} until ${b[0]}`), { noIdx: true })]; W(); A.step('All servers are free, the lightest first.', A.arr('tasks', T), V()); T.forEach((d, j) => { t = Math.max(t, j); const w = !F.length; if (w) t = Math.max(t, B[0][0]); const b = B.filter(x => x[0] <= t); B = B.filter(x => x[0] > t); F.push(...b.map(x => x[1])); W(); const m = `Time ${t}${w ? ' (after waiting)' : ''}: ${b.length ? `server${b.length > 1 ? 's' : ''} ${b.map(x => x[1]).join(', ')} finished; ` : ''}`; const i = F.shift(); B.push([t + d, i]); W(); R[j] = i; A.step(`${m}task ${j} goes to server ${i} until ${t + d}.`, A.arr('tasks', T, { hl: { [j]: 'cur' } }), V(), A.arr('answer', R, { hl: { [j]: 'ok' } })); }); A.step('All tasks are assigned.', A.arr('Result', R));
}
A.scenario('Three servers', '6 tasks', () => run([3, 3, 2], [1, 2, 3, 2, 1, 2]));
A.scenario('Tasks have to wait', '2 servers', () => run([4, 1], [5, 3, 2, 4]));
""",
        ),
    ],
)
