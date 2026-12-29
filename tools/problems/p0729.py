"""729. My Calendar I"""

PROBLEM = dict(
    num=729,
    slug='my-calendar-i',
    title='My Calendar I',
    diff='Medium',
    topic='Design',
    spec=r"""
`book(start, end)` adds the half-open event `[start, end)` and returns true if it overlaps with no earlier booking; otherwise it returns false and adds nothing.

**Example**
```
book(10, 20) → true, book(15, 25) → false, book(20, 30) → true
```

**Constraints**
* `0 <= start < end <= 10^9`, up to `1000` calls
""",
    test=r"""
TEST(examples) {
    MyCalendar c;
    expectTrue(c.book(10, 20));
    expectFalse(c.book(15, 25));
    expectTrue(c.book(20, 30));
    expectFalse(c.book(5, 40));
    expectFalse(c.book(22, 25));
    expectTrue(c.book(5, 10));
}
""",
    versions=[
        dict(
            name='Check all bookings',
            idea='Compare the new event with every booked one.',
            approach=r"""
**Overlap test.** Two half-open intervals overlap exactly if each starts before the other ends.

* Time: **O(n)** — per booking.
* Space: **O(n)** — the bookings.
""",
            code=r"""
class MyCalendar {
    std::vector<std::vector<int>> events;

public:
    bool book(int startTime, int endTime) {
        for (const std::vector<int>& e : events)
            if (startTime < e[1] && e[0] < endTime) return false;
        events.push_back({startTime, endTime});
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(B) {
  const E = []; A.step('Compare each request with all bookings.', A.arr('bookings', [])); for (const [s, e] of B) { const k = E.findIndex(x => s < x[1] && x[0] < e); if (k < 0) E.push([s, e]); A.step(k < 0 ? `book(${s}, ${e}): no overlap, add it.` : `book(${s}, ${e}): overlaps with ${E[k].join('–')}.`, A.arr('bookings', E.map(x => x.join('–')), { noIdx: true, hl: { [k < 0 ? E.length - 1 : k]: k < 0 ? 'ok' : 'bad' } }), A.text('Result', k < 0, k < 0 ? 'ok' : 'bad')); }
}
A.scenario('Touching is allowed', '4 requests', () => run([[10, 20], [15, 25], [20, 30], [5, 10]]));
""",
        ),
        dict(
            name='Neighbours in a sorted map',
            idea='Only the events directly before and after the new one can overlap with it.',
            approach=r"""
**Sorted by start.** A `std::map` maps start to end. The event with the largest start not after the new one must have ended by `start`; the next event must not begin before `end`. As booked events never overlap, no other one can be a problem.

* Time: **O(log n)** — per booking.
* Space: **O(n)** — the bookings.
""",
            code=r"""
class MyCalendar {
    std::map<int, int> events;  // start -> end

public:
    bool book(int startTime, int endTime) {
        auto after = events.lower_bound(startTime);  // first event that starts at or after the new one
        if (after != events.end() && after->first < endTime) return false;
        if (after != events.begin() && std::prev(after)->second > startTime) return false;
        events[startTime] = endTime;
        return true;
    }
};
""",
            trace=r"""
function run(B) {
  const E = []; A.step('Keep the bookings sorted by start.', A.arr('bookings', [])); for (const [s, e] of B) { const p = E.filter(x => x[0] <= s).at(-1), n = E.find(x => x[0] >= s), bad = (p && p[1] > s) || (n && n[0] < e), i = E.indexOf(p), j = E.indexOf(n); const hl = {}; if (p) hl[i] = p[1] > s ? 'bad' : 'cur'; if (n) hl[j] = n[0] < e ? 'bad' : 'cur'; A.step(`book(${s}, ${e}): ${p ? `before it ${p.join('–')}` : 'nothing before'}, ${n ? `after it ${n.join('–')}` : 'nothing after'}. ${bad ? 'Overlap: false.' : 'No overlap: true.'}`, A.arr('bookings', E.map(x => x.join('–')), { noIdx: true, hl }), A.text('Result', !bad, bad ? 'bad' : 'ok')); if (!bad) { E.push([s, e]); E.sort((a, b) => a[0] - b[0]); } } A.step(`${E.length} bookings are in the calendar.`, A.arr('bookings', E.map(x => x.join('–')), { noIdx: true }));
}
A.scenario('Touching is allowed', '4 requests', () => run([[10, 20], [15, 25], [20, 30], [5, 10]]));
A.scenario('A request around another', '4 requests', () => run([[20, 25], [10, 40], [30, 35], [25, 30]]));
""",
        ),
    ],
)
