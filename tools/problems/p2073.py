"""2073. Time Needed to Buy Tickets"""

PROBLEM = dict(
    num=2073,
    slug='time-needed-to-buy-tickets',
    title='Time Needed to Buy Tickets',
    diff='Easy',
    topic='Queue',
    spec=r"""
In each second, the person at the front buys one ticket and goes to the end of the line, or leaves if no more are needed. Return the time until person `k` has bought all tickets.

**Example**
```
tickets = [2,3,2], k = 2   → 6
tickets = [5,1,1,1], k = 0 → 8
```

**Constraints**
* `1 <= n, tickets[i] <= 100`
""",
    test=r"""
static TicketQueue solution;

TEST(examples) {
    expectEqual(6, solution.timeRequiredToBuy({2, 3, 2}, 2));
    expectEqual(8, solution.timeRequiredToBuy({5, 1, 1, 1}, 0));
    expectEqual(1, solution.timeRequiredToBuy({1, 9}, 0));
}
""",
    versions=[
        dict(
            name='Simulate the queue',
            idea='Play every second with a real queue.',
            approach=r"""
**Queue of indices.** Take the front person, count one second, and put them back if they need more tickets.

* Time: **O(n · t)** — `t` is the largest number of tickets.
* Space: **O(n)** — queue and remaining tickets.
""",
            code=r"""
class TicketQueue {
public:
    int timeRequiredToBuy(const std::vector<int>& tickets, int k) {
        std::vector<int> left = tickets;
        std::queue<int> queue;
        for (int i = 0; i < std::ssize(left); ++i) queue.push(i);
        for (int time = 1;; ++time) {
            int i = queue.front();
            queue.pop();
            if (--left[i] > 0) queue.push(i);
            else if (i == k) return time;
        }
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(t, k) {
  const l = t.slice(), q = t.map((_, i) => i), V = h => [A.arr('tickets left', l, { hl: h }), A.arr('queue (person)', q, { noIdx: true, hl: { [q.indexOf(k)]: 'ok' } })]; A.step(`When is person ${k} finished?`, V({ [k]: 'ok' })); for (let s = 1; ; s++) { const i = q.shift(); l[i]--; if (l[i]) q.push(i); A.step(`Second ${s}: person ${i} buys a ticket and ${l[i] ? 'goes to the end' : 'leaves'}.`, V({ [i]: 'cur' })); if (i === k && !l[i]) { A.step(`${s} seconds.`, A.text('Result', s, 'ok')); return; } }
}
A.scenario('Last person', 'k = 2', () => run([2, 3, 2], 2));
""",
        ),
        dict(
            name='Count what each person buys',
            idea='Until person k is finished, everybody buys as many tickets as k, at most what they want.',
            approach=r"""
**Direct formula.** People up to `k` have `tickets[k]` turns before `k` is finished, those behind only `tickets[k] - 1`. Each uses at most as many turns as tickets wanted: add `min(tickets[i], turns)`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class TicketQueue {
public:
    int timeRequiredToBuy(const std::vector<int>& tickets, int k) {
        int time = 0;
        for (int i = 0; i < std::ssize(tickets); ++i)
            time += std::min(tickets[i], i <= k ? tickets[k] : tickets[k] - 1);
        return time;
    }
};
""",
            trace=r"""
function run(t, k) {
  let s = 0; const B = t.map(() => ''); A.step(`Person ${k} needs ${t[k]} turns.`, A.arr('tickets', t, { hl: { [k]: 'ok' } })); t.forEach((x, i) => { const r = i <= k ? t[k] : t[k] - 1; B[i] = Math.min(x, r); s += B[i]; A.step(`Person ${i} has ${r} turn${r === 1 ? '' : 's'} and wants ${x}: buys ${B[i]}.`, A.arr('tickets', t, { hl: { [k]: 'ok', [i]: 'cur' } }), A.arr('bought until then', B, { hl: { [i]: 'cur' } }), A.vars({ time: s })); }); A.step(`${s} seconds.`, A.text('Result', s, 'ok'));
}
A.scenario('Last person', 'k = 2', () => run([2, 3, 2], 2));
A.scenario('Person in the middle', 'k = 1', () => run([4, 3, 5, 1, 2], 1));
""",
        ),
    ],
)
