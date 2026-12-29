"""933. Number of Recent Calls"""

PROBLEM = dict(
    num=933,
    slug='number-of-recent-calls',
    title='Number of Recent Calls',
    diff='Easy',
    topic='Queue',
    spec=r"""
Implement `RecentCounter` with `ping(t)`: record a request at time `t` (strictly increasing) and return how many requests happened in the
inclusive range `[t - 3000, t]`.

**Example**
```
ping(1) → 1, ping(100) → 2, ping(3001) → 3, ping(3002) → 3
```

**Constraints**
* `1 <= t <= 10^9`; at most `10^4` calls.
""",
    test=r"""
TEST(example) {
    RecentCounter r;
    expectEqual(1, r.ping(1));
    expectEqual(2, r.ping(100));
    expectEqual(3, r.ping(3001));
    expectEqual(3, r.ping(3002));
}
""",
    versions=[
        dict(
            name='List and binary search',
            idea='Store all times and search the first one that still counts.',
            approach=r"""
**Nothing is deleted.** The times arrive in ascending order, so the list is sorted. Search the first time that is at least `t - 3000`; all from there on count. The list grows with every call.

* Time: **O(log n)** — one binary search per call.
* Space: **O(n)** — all calls so far.
""",
            code=r"""
class RecentCounter {
    std::vector<int> times;

public:
    int ping(int t) {
        times.push_back(t);
        return static_cast<int>(times.end() - std::lower_bound(times.begin(), times.end(), t - 3000));
    }
};
""",
            tc='logn',
            sc='n',
            trace=r"""
function run(P) {
  const T = []; A.step('A call counts for 3000 milliseconds.', A.arr('times', T)); for (const t of P) { T.push(t); const i = T.findIndex(x => x >= t - 3000); A.step(`ping ${t}: append it.`, A.arr('times', T, { hl: { [T.length - 1]: 'cur' } })); A.step(`The first time from ${t - 3000} on is at ${i}: ${T.length - i} call${T.length - i > 1 ? 's' : ''}.`, A.arr('times', T, { range: [i, T.length - 1], hl: { [i]: 'ok' } }), A.text('Returned', T.length - i, 'ok')); }
}
A.scenario('Four calls', '1, 100, 3001, 3002', () => run([1, 100, 3001, 3002]));
A.scenario('Long pause', '10, 20, 9000', () => run([10, 20, 9000]));
""",
        ),
        dict(
            name='Sliding queue',
            idea='Keep pings in a queue and drop those older than t − 3000 from the front.',
            approach=r"""
**Queue window.** Append `t`; pop from the front while the front is less than `t - 3000`; return the size.

* Time: **O(1)** — amortized per ping (each time is added and removed once).
* Space: **O(W)** — the pings within the last 3000 ms.
""",
            code=r"""
class RecentCounter {
    std::queue<int> pings;

public:
    int ping(int t) {
        pings.push(t);
        while (pings.front() < t - 3000) pings.pop();
        return std::ssize(pings);
    }
};
""",
            trace=r"""
A.scenario('Four pings', 'ping 1, 100, 3001, 3002', () => {
  const q = [];
  for (const t of [1, 100, 3001, 3002]) {
    q.push(t); const dropped = []; while (q[0] < t - 3000) dropped.push(q.shift());
    A.step(`ping(${t}): the window is [${t - 3000}, ${t}].${dropped.length ? ` Drop ${dropped.join(', ')}.` : ''} ${q.length} call${q.length > 1 ? 's' : ''} in range.`, A.arr('queue', q, { hl: { [q.length - 1]: 'ok' } }), A.text('ping returns', q.length, 'ok'));
  }
});
""",
        ),
    ],
)
