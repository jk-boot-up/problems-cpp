"""2365. Task Scheduler II"""

PROBLEM = dict(
    num=2365,
    slug='task-scheduler-ii',
    title='Task Scheduler II',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Complete the tasks in the given order, one per day. After a task, at least `space` days must pass before the next one of the same type. Return the smallest number of days.

**Example**
```
tasks = [1,2,1,2,3,1], space = 3 → 9
tasks = [5,8,8,5], space = 2     → 6
```

**Constraints**
* `1 <= tasks.length <= 10^5`
""",
    test=r"""
static TaskSchedulerInOrder solution;

TEST(examples) {
    expectEqual(9LL, solution.taskSchedulerII({1, 2, 1, 2, 3, 1}, 3));
    expectEqual(6LL, solution.taskSchedulerII({5, 8, 8, 5}, 2));
    expectEqual(3LL, solution.taskSchedulerII({1, 2, 3}, 1));
    expectEqual(7LL, solution.taskSchedulerII({4, 4, 4}, 2));
}
""",
    versions=[
        dict(
            name='Look back at recent tasks',
            idea='Store the day of each task and search backwards for the same type.',
            approach=r"""
**Short search.** Only the last `space` tasks can force a break, because older ones are far enough away in any case. Without a map, this search costs up to `space` steps.

* Time: **O(n · space)** — a backwards search per task.
* Space: **O(n)** — the days.
""",
            code=r"""
class TaskSchedulerInOrder {
public:
    long long taskSchedulerII(const std::vector<int>& tasks, int space) {
        std::vector<long long> day(tasks.size());
        for (int i = 0; i < std::ssize(tasks); ++i) {
            day[i] = i == 0 ? 1 : day[i - 1] + 1;
            for (int j = i - 1; j >= std::max(0, i - space); --j) {
                if (tasks[j] != tasks[i]) continue;
                day[i] = std::max(day[i], day[j] + space + 1);
                break;
            }
        }
        return day[std::ssize(tasks) - 1];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, s) {
  const d = []; A.step(`For each task, look back at ${s} tasks at most.`, A.arr('tasks', a)); a.forEach((t, i) => { d[i] = i ? d[i - 1] + 1 : 1; let j = i - 1; while (j >= Math.max(0, i - s) && a[j] !== t) j--; const f = j >= Math.max(0, i - s); if (f) d[i] = Math.max(d[i], d[j] + s + 1); A.step(f ? `Task ${t} was last done on day ${d[j]}: day ${d[i]}.` : `No ${t} among the last ${Math.min(i, s)} tasks: day ${d[i]}.`, A.arr('tasks', a, { hl: { ...(f ? { [j]: 'alt' } : {}), [i]: 'cur' } }), A.arr('day', d, { hl: { [i]: 'ok' } })); }); A.step(`${d.at(-1)} days.`, A.text('Result', d.at(-1), 'ok'));
}
A.scenario('Waiting twice', 'space = 3', () => run([1, 2, 1, 2, 3, 1], 3));
""",
        ),
        dict(
            name='Remember the last day of each type',
            idea='Jump directly to the first day on which the next task is allowed.',
            approach=r"""
**No choice.** The order is fixed, so do each task as early as possible: on the next day, or on `last day of this type + space + 1` if that is later.

* Time: **O(n)** — one map operation per task.
* Space: **O(n)** — one entry per type.
""",
            code=r"""
class TaskSchedulerInOrder {
public:
    long long taskSchedulerII(const std::vector<int>& tasks, int space) {
        MyHashMap<int, long long> last;
        long long day = 0;
        for (int t : tasks) {
            ++day;
            std::optional<long long> before = last.get(t);
            if (before.has_value()) day = std::max(day, (*before) + space + 1);
            last[t] = day;
        }
        return day;
    }
};
""",
            trace=r"""
function run(a, s) {
  const l = {}, D = []; let d = 0; A.step(`At least ${s} days between equal tasks.`, A.arr('tasks', a)); a.forEach((t, i) => { const e = d + 1, m = l[t] === undefined ? 0 : l[t] + s + 1; d = Math.max(e, m); for (let k = e; k < d; k++) D.push('–'); D.push(t); l[t] = d; A.step(d > e ? `Task ${t}: allowed from day ${m}, so rest ${d - e} day${d - e > 1 ? 's' : ''}.` : `Task ${t} on day ${d}.`, A.arr('tasks', a, { hl: { [i]: 'cur' } }), A.arr('days', D, { hl: { [d - 1]: 'ok' } }), A.map('last day', l, { hl: t })); }); A.step(`${d} days.`, A.text('Result', d, 'ok'));
}
A.scenario('Waiting twice', 'space = 3', () => run([1, 2, 1, 2, 3, 1], 3));
A.scenario('Equal neighbours', 'space = 2', () => run([5, 8, 8, 5], 2));
""",
        ),
    ],
)
