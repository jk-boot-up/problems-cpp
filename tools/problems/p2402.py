"""2402. Meeting Rooms III"""

PROBLEM = dict(
    num=2402,
    slug='meeting-rooms-iii',
    title='Meeting Rooms III',
    diff='Hard',
    topic='Heap',
    spec=r"""
There are `n` rooms. Meetings `[start, end)` are served in order of start: each takes the lowest-numbered free room, or, if all are busy, waits for the first room to become free
and keeps its duration. Return the room that hosted the most meetings (lowest number on ties).

**Example**
```
n = 2, [[0,10],[1,5],[2,7],[3,4]]         → 0
n = 3, [[1,20],[2,10],[3,5],[4,9],[6,8]]  → 1
```

**Constraints**
* `1 <= n <= 100`, up to `10^5` meetings, start times are distinct
""",
    test=r"""
static MeetingRoomsIII solution;

TEST(examples) {
    expectEqual(0, solution.mostBooked(2, {{0, 10}, {1, 5}, {2, 7}, {3, 4}}));
    expectEqual(1, solution.mostBooked(3, {{1, 20}, {2, 10}, {3, 5}, {4, 9}, {6, 8}}));
    expectEqual(0, solution.mostBooked(4, {{18, 19}, {3, 12}, {17, 19}, {2, 13}, {7, 10}}));
    expectEqual(0, solution.mostBooked(1, {{5, 6}}));
}
""",
    versions=[
        dict(
            name='Scan the rooms',
            idea='Store when each room becomes free and check all rooms for every meeting.',
            approach=r"""
**Direct simulation.** `freeAt[r]` is the end of the last meeting in room `r`. For each meeting look for the first room with `freeAt <= start`; if there is none, use the one with the
smallest `freeAt`.

* Time: **O(m log m + m · n)** — a scan of all rooms per meeting.
* Space: **O(n + m)** — the free times and the sorted copy.
""",
            code=r"""
class MeetingRoomsIII {
public:
    int mostBooked(int n, const std::vector<std::vector<int>>& meetings) {
        std::vector<std::vector<int>> m = meetings;
        std::stable_sort(m.begin(), m.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<long long> freeAt(n);
        std::vector<int> count(n);
        for (const std::vector<int>& x : m) {
            int room = 0;
            for (int r = 0; r < n; ++r) {
                if (freeAt[r] <= x[0]) {
                    room = r;
                    break;
                }
                if (freeAt[r] < freeAt[room]) room = r;
            }
            freeAt[room] = (std::max<long long>(freeAt[room], x[0])) + x[1] - x[0];
            ++count[room];
        }
        int best = 0;
        for (int i = 1; i < n; ++i)
            if (count[i] > count[best]) best = i;
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, ms) {
  const f = new Array(n).fill(0), c = new Array(n).fill(0); A.step('Remember when each room becomes free.', A.arr('free at', f), A.arr('meetings per room', c));
  for (const [s, e] of ms.slice().sort((a, b) => a[0] - b[0])) { let r = f.findIndex(t => t <= s); const w = r < 0; if (w) r = f.indexOf(Math.min(...f)); f[r] = Math.max(f[r], s) + e - s; c[r]++; A.step(`Meeting ${s}–${e}: ${w ? `all busy, room ${r} frees up first` : `room ${r} is the first free one`}. It is taken until ${f[r]}.`, A.arr('free at', f, { hl: { [r]: w ? 'alt' : 'ok' } }), A.arr('meetings per room', c, { hl: { [r]: 'cur' } })); }
  const b = c.indexOf(Math.max(...c)); A.step(`Room ${b} hosted the most.`, A.text('Result', b, 'ok'));
}
A.scenario('Three rooms', '5 meetings', () => run(3, [[1, 20], [2, 10], [3, 5], [4, 9], [6, 8]]));
""",
        ),
        dict(
            name='Two heaps: free and busy rooms',
            idea='One heap hands out the lowest free room; the other says which busy room frees up first.',
            approach=r"""
**Two heaps.** `free` holds room numbers; `busy` holds `(end time, room)`. At each meeting, move rooms that have ended to `free`. If one is free, use the lowest. Otherwise pop
the earliest `(end, room)` and book it again until `end + duration`. Delayed ends can exceed `int`, so use `long long`.

* Time: **O(m log m + m log n)** — sorting, then heap operations.
* Space: **O(n + m)** — heaps and the sorted copy.
""",
            code=r"""
class MeetingRoomsIII {
public:
    int mostBooked(int n, const std::vector<std::vector<int>>& meetings) {
        std::vector<std::vector<int>> m = meetings;
        std::stable_sort(m.begin(), m.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::priority_queue<int, std::vector<int>, std::greater<>> free;
        auto busyOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] > b[1];
        };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(busyOrder)> busy(
            busyOrder);
        for (int i = 0; i < n; ++i) free.push(i);
        std::vector<int> count(n);
        for (const std::vector<int>& x : m) {
            while (!busy.empty() && busy.top()[0] <= x[0]) {
                free.push(static_cast<int>(busy.top()[1]));
                busy.pop();
            }
            int room;
            long long end = x[1];
            if (!free.empty()) {
                room = free.top();
                free.pop();
            } else {
                std::vector<long long> first = busy.top();
                busy.pop();
                room = static_cast<int>(first[1]);
                end = first[0] + x[1] - x[0];
            }
            ++count[room];
            busy.push({end, room});
        }
        int best = 0;
        for (int i = 1; i < n; ++i)
            if (count[i] > count[best]) best = i;
        return best;
    }
};
""",
            trace=r"""
function run(n, ms) {
  const free = [...Array(n).keys()], cnt = new Array(n).fill(0); let busy = []; const V = r => [A.arr('free rooms', free, { noIdx: true }), A.arr('busy: room until time', busy.map(b => `${b[1]} until ${b[0]}`), { noIdx: true }), A.arr('meetings per room', cnt, { hl: r === undefined ? {} : { [r]: 'cur' } })];
  A.step(`${n} rooms are free.`, V());
  for (const [s, e] of ms.slice().sort((a, b) => a[0] - b[0])) { const done = busy.filter(b => b[0] <= s); busy = busy.filter(b => b[0] > s); done.forEach(b => free.push(b[1])); free.sort((a, b) => a - b); let r, end = e, say; if (free.length) { r = free.shift(); say = `takes the lowest free room, ${r}`; } else { const b = busy.shift(); r = b[1]; end = b[0] + e - s; say = `waits until ${b[0]} for room ${r} and ends at ${end}`; } cnt[r]++; busy.push([end, r]); busy.sort((a, b) => a[0] - b[0] || a[1] - b[1]); A.step(`Meeting ${s}–${e} ${say}.`, V(r)); }
  const b = cnt.indexOf(Math.max(...cnt)); A.step(`Room ${b} hosted the most: ${cnt[b]}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two rooms', '4 meetings', () => run(2, [[0, 10], [1, 5], [2, 7], [3, 4]]));
A.scenario('Three rooms', '5 meetings', () => run(3, [[1, 20], [2, 10], [3, 5], [4, 9], [6, 8]]));
""",
        ),
    ],
)
