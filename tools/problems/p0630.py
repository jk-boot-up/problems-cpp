"""630. Course Schedule III"""

PROBLEM = dict(
    num=630,
    slug='course-schedule-iii',
    title='Course Schedule III',
    diff='Hard',
    topic='Heap',
    spec=r"""
`courses[i] = [duration, lastDay]`: a course takes `duration` days without interruption and must be finished by `lastDay`. Only one at a time is possible, starting on day 1. Return the largest number of courses.

**Example**
```
[[100,200],[200,1300],[1000,1250],[2000,3200]] → 3
[[3,2],[4,3]]                                  → 0
```

**Constraints**
* `1 <= courses.length <= 10^4`
""",
    test=r"""
static CourseSchedule solution;

TEST(examples) {
    expectEqual(3, solution.scheduleCourse({{100, 200}, {200, 1300}, {1000, 1250}, {2000, 3200}}));
    expectEqual(1, solution.scheduleCourse({{1, 2}}));
    expectEqual(0, solution.scheduleCourse({{3, 2}, {4, 3}}));
    expectEqual(4, solution.scheduleCourse({{5, 5}, {4, 6}, {2, 6}, {1, 8}, {3, 10}}));
}
""",
    versions=[
        dict(
            name='Shortest time per number of courses',
            idea='Store how early `k` courses can be finished.',
            approach=r"""
**Knapsack by count.** Go through the courses by deadline. `finish[k]` is the shortest total time for `k` of them. A course can extend `k` courses if it still ends by its deadline.

* Time: **O(n²)** — all counts for every course.
* Space: **O(n)** — one time per count.
""",
            code=r"""
class CourseSchedule {
public:
    int scheduleCourse(const std::vector<std::vector<int>>& courses) {
        std::vector<std::vector<int>> byDeadline = courses;
        std::stable_sort(byDeadline.begin(), byDeadline.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        std::vector<int> finish(courses.size() + 1);
        int most = 0;
        for (const std::vector<int>& c : byDeadline) {
            for (int k = most; k >= 0; --k) {
                int end = finish[k] + c[0];
                if (end > c[1]) continue;
                if (k == most) finish[++most] = end;
                else finish[k + 1] = std::min(finish[k + 1], end);
            }
        }
        return most;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(C) {
  C = C.slice().sort((a, b) => a[1] - b[1]); const L = C.map(c => `${c[0]} by ${c[1]}`), F = [0]; A.step('Shortest time for each number of courses.', A.arr('courses (days by deadline)', L, { noIdx: true }), A.arr('finish by count', F)); C.forEach(([d, e], i) => { const h = {}; for (let k = F.length - 1; k >= 0; k--) { const x = F[k] + d; if (x <= e && (F[k + 1] === undefined || x < F[k + 1])) { F[k + 1] = x; h[k + 1] = 'ok'; } } A.step(`Course of ${d} days by day ${e}: ${Object.keys(h).length ? `better times for ${Object.keys(h).join(', ')}` : 'no improvement'}.`, A.arr('courses (days by deadline)', L, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('finish by count', F, { hl: h })); }); A.step(`${F.length - 1} courses.`, A.text('Result', F.length - 1, 'ok'));
}
A.scenario('Longer course is replaced', '5 courses', () => run([[5, 5], [4, 6], [2, 6], [1, 8], [3, 10]]));
""",
        ),
        dict(
            name='Replace the longest course',
            idea='Take courses by deadline; if the time does not suffice, drop the longest one taken.',
            approach=r"""
**Earliest deadline first.** Any set of courses that can be taken can also be taken in the order of the deadlines. Take each course; if the total time then exceeds its deadline, remove the longest one so far. The number stays the same, and the time gets as short as possible for the future.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — the heap.
""",
            code=r"""
class CourseSchedule {
public:
    int scheduleCourse(const std::vector<std::vector<int>>& courses) {
        std::vector<std::vector<int>> byDeadline = courses;
        std::stable_sort(byDeadline.begin(), byDeadline.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        std::priority_queue<int> taken;
        int time = 0;
        for (const std::vector<int>& c : byDeadline) {
            taken.push(c[0]);
            time += c[0];
            if (time > c[1]) {
                time -= taken.top();
                taken.pop();
            }
        }
        return std::ssize(taken);
    }
};
""",
            trace=r"""
function run(C) {
  C = C.slice().sort((a, b) => a[1] - b[1]); const L = C.map(c => `${c[0]} by ${c[1]}`), K = []; let t = 0; A.step('Sort by deadline.', A.arr('courses (days by deadline)', L, { noIdx: true })); C.forEach(([d, e], i) => { K.push(d); K.sort((a, b) => b - a); t += d; const o = t <= e; A.step(`Take the course of ${d} days: finished on day ${t}${o ? '' : `, too late for ${e}`}.`, A.arr('courses (days by deadline)', L, { noIdx: true, hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('taken (longest first)', K, { noIdx: true }), A.vars({ time: t })); if (!o) { const x = K.shift(); t -= x; A.step(`Drop the longest one, ${x} days.`, A.arr('taken (longest first)', K, { noIdx: true }), A.vars({ time: t })); } }); A.step(`${K.length} course${K.length === 1 ? '' : 's'}.`, A.text('Result', K.length, K.length ? 'ok' : 'bad'));
}
A.scenario('Longer course is replaced', '5 courses', () => run([[5, 5], [4, 6], [2, 6], [1, 8], [3, 10]]));
A.scenario('One does not fit', '4 courses', () => run([[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]));
""",
        ),
    ],
)
