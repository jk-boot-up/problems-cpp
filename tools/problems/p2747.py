"""2747. Count Zero Request Servers"""

PROBLEM = dict(
    num=2747,
    slug='count-zero-request-servers',
    title='Count Zero Request Servers',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
`logs[i] = [server, time]` is a request. For each query time `q`, return how many of the servers `1 … n` received no request from `q - x` to `q` inclusive.

**Example**
```
n = 3, logs = [[1,3],[2,6],[1,5]], x = 5, queries = [10,11]      → [1,2]
n = 3, logs = [[2,4],[2,1],[1,2],[3,1]], x = 2, queries = [3,4]  → [0,1]
```

**Constraints**
* up to `10^5` servers, logs and queries
""",
    test=r"""
static ZeroRequestServers solution;

TEST(examples) {
    expectEqual({1, 2}, solution.countServers(3, {{1, 3}, {2, 6}, {1, 5}}, 5, {10, 11}));
    expectEqual({0, 1}, solution.countServers(3, {{2, 4}, {2, 1}, {1, 2}, {3, 1}}, 2, {3, 4}));
    expectEqual({1, 2, 0}, solution.countServers(2, {{1, 3}, {2, 9}, {1, 8}}, 2, {4, 6, 10}));
}
""",
    versions=[
        dict(
            name='Scan all logs per query',
            idea='Mark the servers with a request in the window for each query.',
            approach=r"""
**Direct.** Each query starts with empty marks and reads all logs.

* Time: **O(q · (l + n))** — all logs for each query.
* Space: **O(n)** — the marks.
""",
            code=r"""
class ZeroRequestServers {
public:
    std::vector<int> countServers(int n, const std::vector<std::vector<int>>& logs, int x,
                                  const std::vector<int>& queries) {
        std::vector<int> answer(queries.size());
        for (int i = 0; i < std::ssize(queries); ++i) {
            std::vector<bool> active(n + 1);
            answer[i] = n;
            for (const std::vector<int>& l : logs) {
                if (l[1] < queries[i] - x || l[1] > queries[i] || active[l[0]]) continue;
                active[l[0]] = true;
                --answer[i];
            }
        }
        return answer;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, L, x, Q) {
  const R = Q.map(() => ''), T = L.map(l => `${l[1]}: s${l[0]}`); A.step('Read all logs (time: server) for each query.', A.arr('logs', T, { noIdx: true }), A.arr('queries', Q)); Q.forEach((q, i) => { const o = L.map(l => l[1] >= q - x && l[1] <= q), S = new Set(L.filter((_, k) => o[k]).map(l => l[0])); R[i] = n - S.size; A.step(`Query ${q}: ${o.filter(Boolean).length} log${o.filter(Boolean).length === 1 ? ' lies' : 's lie'} between ${q - x} and ${q}.`, A.arr('logs', T, { noIdx: true, hl: Object.fromEntries(o.map((y, k) => [k, y ? 'ok' : ''])) }), A.arr('servers', [...Array(n).keys()].map(k => k + 1), { noIdx: true, hl: Object.fromEntries([...Array(n).keys()].map(k => [k, S.has(k + 1) ? 'ok' : 'bad'])) }), A.arr('answers', R, { hl: { [i]: 'ok' } })); }); A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Queries out of order', '4 servers', () => run(4, [[1, 3], [2, 6], [1, 5], [4, 9]], 3, [10, 5, 8]));
""",
        ),
        dict(
            name='Queries in order of time',
            idea='Sort logs and queries; the time window then only moves forward.',
            approach=r"""
**Offline.** The order in which queries are answered is free. With rising times, both borders of the window over the sorted logs only move to the right. A counter per server and the number of servers with a counter above 0 give each answer directly.

* Time: **O(l log l + q log q + n)** — sorting logs and queries.
* Space: **O(n + l + q)** — counters and sorted copies.
""",
            code=r"""
class ZeroRequestServers {
public:
    std::vector<int> countServers(int n, const std::vector<std::vector<int>>& logs, int x,
                                  const std::vector<int>& queries) {
        std::vector<std::vector<int>> byTime = logs;
        std::stable_sort(byTime.begin(), byTime.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        std::vector<int> order(queries.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return queries[a] < queries[b]; });
        std::vector<int> count(n + 1);
        std::vector<int> answer(queries.size());
        int from = 0, to = 0, active = 0;
        for (int i : order) {
            for (; to < std::ssize(byTime) && byTime[to][1] <= queries[i]; ++to)
                if (count[byTime[to][0]]++ == 0) ++active;
            for (; from < to && byTime[from][1] < queries[i] - x; ++from)
                if (--count[byTime[from][0]] == 0) --active;
            answer[i] = n - active;
        }
        return answer;
    }
};
""",
            trace=r"""
function run(n, L, x, Q) {
  L = L.slice().sort((a, b) => a[1] - b[1]); const O = Q.map((_, i) => i).sort((a, b) => Q[a] - Q[b]), C = new Array(n).fill(0), R = Q.map(() => ''), T = L.map(l => `${l[1]}: s${l[0]}`); let f = 0, t = 0; A.step('Sort the logs (time: server) and answer the queries in order of time.', A.arr('logs', T, { noIdx: true }), A.arr('queries', Q)); for (const i of O) { const a = t, b = f; while (t < L.length && L[t][1] <= Q[i]) C[L[t++][0] - 1]++; while (f < t && L[f][1] < Q[i] - x) C[L[f++][0] - 1]--; R[i] = C.filter(c => !c).length; A.step(`Query ${Q[i]}: window ${Q[i] - x} to ${Q[i]}, ${t - a} log${t - a === 1 ? '' : 's'} added, ${f - b} removed.`, A.arr('logs', T, { noIdx: true, range: [f, t - 1] }), A.arr('requests of servers 1 to n', C, { noIdx: true, hl: Object.fromEntries(C.map((c, k) => [k, c ? 'ok' : 'bad'])) })); A.step(`${R[i]} server${R[i] === 1 ? '' : 's'} without a request.`, A.arr('queries', Q, { hl: { [i]: 'cur' } }), A.arr('answers', R, { hl: { [i]: 'ok' } })); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Queries out of order', '4 servers', () => run(4, [[1, 3], [2, 6], [1, 5], [4, 9]], 3, [10, 5, 8]));
A.scenario('Two queries', '3 servers', () => run(3, [[1, 3], [2, 6], [1, 5]], 5, [10, 11]));
""",
        ),
    ],
)
