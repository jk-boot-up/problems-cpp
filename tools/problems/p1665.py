"""1665. Minimum Initial Energy to Finish Tasks"""

PROBLEM = dict(
    num=1665,
    slug='minimum-initial-energy-to-finish-tasks',
    title='Minimum Initial Energy to Finish Tasks',
    diff='Hard',
    topic='Greedy',
    spec=r"""
Task `[actual, minimum]` can only be started with at least `minimum` energy and uses `actual` of it. In a freely chosen order, return the smallest initial energy that allows all tasks.

**Example**
```
[[1,2],[2,4],[4,8]]                   → 8
[[1,3],[2,4],[10,11],[10,12],[8,9]]   → 32
```

**Constraints**
* `1 <= tasks.length <= 10^5`, `actual <= minimum <= 10^4`
""",
    test=r"""
static MinimumEffort solution;

TEST(examples) {
    expectEqual(8, solution.minimumEffort({{1, 2}, {2, 4}, {4, 8}}));
    expectEqual(32, solution.minimumEffort({{1, 3}, {2, 4}, {10, 11}, {10, 12}, {8, 9}}));
    expectEqual(27, solution.minimumEffort({{1, 7}, {2, 8}, {3, 9}, {4, 10}, {5, 11}, {6, 12}}));
}
""",
    versions=[
        dict(
            name='Backwards from the last task',
            idea='Go through the tasks in reverse and compute the energy needed before each.',
            approach=r"""
**Need before a task.** If `need` energy is required after a task, then `max(minimum, need + actual)` is required before it. Start with 0 after the last task, which is the one with the smallest reserve.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MinimumEffort {
public:
    int minimumEffort(const std::vector<std::vector<int>>& tasks) {
        std::vector<std::vector<int>> order = tasks;
        std::stable_sort(order.begin(), order.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[1] - a[0] < b[1] - b[0];
        });
        int need = 0;
        for (const std::vector<int>& t : order) need = std::max(t[1], need + t[0]);
        return need;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(T) {
  const o = T.slice().sort((a, b) => a[1] - a[0] - b[1] + b[0]), L = o.map(t => `uses ${t[0]}, needs ${t[1]}`); let n = 0; A.step('Sort by the reserve, smallest first: this is the reversed order of work.', A.arr('tasks, last one first', L, { noIdx: true })); o.forEach((t, i) => { const p = n; n = Math.max(t[1], n + t[0]); A.step(`Before this task: max(${t[1]}, ${p} + ${t[0]}) = ${n}.`, A.arr('tasks, last one first', L, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ need: n })); }); A.step(`Initial energy ${n}.`, A.text('Result', n, 'ok'));
}
A.scenario('Five tasks', '5 tasks', () => run([[1, 3], [2, 4], [10, 11], [10, 12], [8, 9]]));
""",
        ),
        dict(
            name='Largest reserve first',
            idea='Do the tasks with the largest difference between required and used energy first.',
            approach=r"""
**Sort by `minimum - actual`.** What a task requires but does not use is still there for later tasks, so tasks with a large reserve come early. Swapping two neighbours in the wrong order never raises the need. Then go through the tasks: if the current energy is below the minimum, the initial energy had to be higher by the difference.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MinimumEffort {
public:
    int minimumEffort(const std::vector<std::vector<int>>& tasks) {
        std::vector<std::vector<int>> order = tasks;
        std::stable_sort(order.begin(), order.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] - a[1] < b[0] - b[1];
        });
        int initial = 0, energy = 0;
        for (const std::vector<int>& t : order) {
            if (energy < t[1]) {
                initial += t[1] - energy;
                energy = t[1];
            }
            energy -= t[0];
        }
        return initial;
    }
};
""",
            trace=r"""
function run(T) {
  const o = T.slice().sort((a, b) => a[0] - a[1] - b[0] + b[1]), L = o.map(t => `uses ${t[0]}, needs ${t[1]}`); let s = 0, e = 0; A.step('Sort by the reserve: needed minus used, largest first.', A.arr('tasks', L, { noIdx: true }), A.arr('reserve', o.map(t => t[1] - t[0]))); o.forEach((t, i) => { const d = Math.max(0, t[1] - e); s += d; e += d - t[0]; A.step(`${d ? `Energy is short by ${d}: start with that much more. ` : 'Enough energy. '}After the task, ${e} is left.`, A.arr('tasks', L, { noIdx: true, hl: { [i]: d ? 'cur' : 'ok' } }), A.vars({ initial: s, energy: e })); }); A.step(`Initial energy ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Growing reserve', '3 tasks', () => run([[1, 2], [2, 4], [4, 8]]));
A.scenario('Five tasks', '5 tasks', () => run([[1, 3], [2, 4], [10, 11], [10, 12], [8, 9]]));
""",
        ),
    ],
)
