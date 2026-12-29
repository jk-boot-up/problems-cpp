"""3408. Design Task Manager"""

PROBLEM = dict(
    num=3408,
    slug='design-task-manager',
    title='Design Task Manager',
    diff='Medium',
    topic='Design',
    spec=r"""
Tasks are `[userId, taskId, priority]`. Support `add(userId, taskId, priority)`, `edit(taskId, newPriority)`, `rmv(taskId)` and `execTop()`, which removes the task with the highest priority (for ties, the highest `taskId`) and returns its user, or -1 if there is none.

**Example**
```
tasks = [[1,101,10],[2,102,20],[3,103,15]]
add(4,104,5), edit(102,8), execTop() → 3, rmv(101), add(5,105,15), execTop() → 5
```

**Constraints**
* up to `10^5` tasks and `2 * 10^5` calls
""",
    test=r"""
TEST(examples) {
    TaskManager m({{1, 101, 10}, {2, 102, 20}, {3, 103, 15}});
    m.add(4, 104, 5);
    m.edit(102, 8);
    expectEqual(3, m.execTop());
    m.rmv(101);
    m.add(5, 105, 15);
    expectEqual(5, m.execTop());
    m.edit(104, 8);
    expectEqual(4, m.execTop());
    expectEqual(2, m.execTop());
    expectEqual(-1, m.execTop());
}
""",
    versions=[
        dict(
            name='Sorted set',
            idea='Keep exactly one entry per task in a sorted set and remove it when something changes.',
            approach=r"""
**No outdated entries.** The set is ordered by priority and task id. Thanks to the map, the old entry of a task is known and can be deleted directly.

* Time: **O(log n)** — per call.
* Space: **O(n)** — one entry per task.
""",
            code=r"""
class TaskManager {
    struct Task {
        int priority;
        int id;
        int user;

        bool operator<(const Task& o) const { return priority != o.priority ? priority < o.priority : id < o.id; }
    };

    MyHashMap<int, Task> tasks;
    std::set<Task> order;  // the most urgent task is last

public:
    explicit TaskManager(const std::vector<std::vector<int>>& tasks) {
        for (const std::vector<int>& t : tasks) add(t[0], t[1], t[2]);
    }

    void add(int userId, int taskId, int priority) {
        Task task{priority, taskId, userId};
        tasks[taskId] = task;
        order.insert(task);
    }

    void edit(int taskId, int newPriority) {
        int user = tasks.at(taskId).user;
        rmv(taskId);
        add(user, taskId, newPriority);
    }

    void rmv(int taskId) {
        order.erase(tasks.at(taskId));
        tasks.erase(taskId);
    }

    int execTop() {
        if (order.empty()) return -1;
        Task top = *order.rbegin();
        rmv(top.id);
        return top.user;
    }
};
""",
            tc='logn',
            sc='n',
            trace=r"""
function run(T, O) {
  let S = T.map(([u, t, p]) => [p, t, u]); const V = t => { S.sort((a, b) => a[0] - b[0] || a[1] - b[1]); return A.arr('sorted set (priority: task of user)', S.map(([p, q, u]) => `${p}: ${q} of ${u}`), { noIdx: true, hl: { [S.findIndex(x => x[1] === t)]: 'cur' } }); }; A.step('One entry per task, ordered by priority.', V()); for (const [o, ...x] of O) { if (o === 'add') { S.push([x[2], x[1], x[0]]); A.step(`add(${x.join(', ')}).`, V(x[1])); } else if (o === 'edit') { const e = S.find(y => y[1] === x[0]); S = S.filter(y => y !== e); S.push([x[1], x[0], e[2]]); A.step(`edit(${x.join(', ')}): remove the old entry, insert the new one.`, V(x[0])); } else if (o === 'rmv') { S = S.filter(y => y[1] !== x[0]); A.step(`rmv(${x[0]}).`, V()); } else { const e = S.pop(); A.step(e ? `execTop(): the last entry is task ${e[1]} of user ${e[2]}.` : 'execTop(): the set is empty.', V(), A.text('Result', e ? e[2] : -1, e ? 'ok' : 'bad')); } }
}
A.scenario('Changed priority', '6 calls', () => run([[1, 101, 10], [2, 102, 20], [3, 103, 15]], [['add', 4, 104, 5], ['edit', 102, 8], ['exec'], ['rmv', 101], ['add', 5, 105, 15], ['exec']]));
""",
        ),
        dict(
            name='Heap with outdated entries',
            idea='Changes add a new entry; old ones are recognized and skipped at the top.',
            approach=r"""
**Lazy deletion.** A map holds the current user and priority of each task. `edit` updates the map and adds a new heap entry; `rmv` only deletes from the map. `execTop` removes entries until one agrees with the map.

* Time: **O(log n)** — amortized per call; every entry is removed once.
* Space: **O(n + c)** — tasks and up to one entry per change.
""",
            code=r"""
class TaskManager {
    struct Task {
        int user;
        int priority;
    };

    MyHashMap<int, Task> tasks;                     // taskId -> its current state
    std::priority_queue<std::pair<int, int>> heap;  // priority, taskId; may hold outdated entries

public:
    explicit TaskManager(const std::vector<std::vector<int>>& tasks) {
        for (const std::vector<int>& t : tasks) add(t[0], t[1], t[2]);
    }

    void add(int userId, int taskId, int priority) {
        tasks[taskId] = {userId, priority};
        heap.emplace(priority, taskId);
    }

    void edit(int taskId, int newPriority) { add(tasks.at(taskId).user, taskId, newPriority); }

    void rmv(int taskId) { tasks.erase(taskId); }

    int execTop() {
        while (!heap.empty()) {
            auto [priority, taskId] = heap.top();
            heap.pop();
            std::optional<Task> task = tasks.get(taskId);
            if (!task || task->priority != priority) continue;
            tasks.erase(taskId);
            return task->user;
        }
        return -1;
    }
};
""",
            trace=r"""
function run(T, O) {
  const M = {}, H = []; const add = (u, t, p) => { M[t] = [u, p]; H.push([p, t]); H.sort((a, b) => b[0] - a[0] || b[1] - a[1]); }; T.forEach(x => add(...x)); const V = h => [A.map('current tasks', Object.fromEntries(Object.entries(M).map(([t, [u, p]]) => [t, `user ${u}, priority ${p}`])), { hl: h }), A.arr('heap (priority: task)', H.map(([p, t]) => `${p}: ${t}`), { noIdx: true, hl: Object.fromEntries(H.map(([p, t], i) => [i, M[t]?.[1] === p ? '' : 'bad'])) })]; A.step('All tasks are in the map and in the heap.', V()); for (const [o, ...x] of O) { if (o === 'add') { add(...x); A.step(`add(${x.join(', ')}).`, V(x[1])); } else if (o === 'edit') { add(M[x[0]][0], x[0], x[1]); A.step(`edit(${x.join(', ')}): a new entry, the old one is outdated.`, V(x[0])); } else if (o === 'rmv') { delete M[x[0]]; A.step(`rmv(${x[0]}): only delete it from the map.`, V()); } else { const d = []; let r = -1, k; while (H.length) { const [p, t] = H.shift(); if (M[t]?.[1] !== p) { d.push(`${p}: ${t}`); continue; } r = M[t][0]; k = t; delete M[t]; break; } A.step(`execTop(): ${d.length ? `skip the outdated ${d.join(', ')}; ` : ''}${r < 0 ? 'nothing is left' : `task ${k} of user ${r}`}.`, V(), A.text('Result', r, r < 0 ? 'bad' : 'ok')); } }
}
A.scenario('Changed priority', '6 calls', () => run([[1, 101, 10], [2, 102, 20], [3, 103, 15]], [['add', 4, 104, 5], ['edit', 102, 8], ['exec'], ['rmv', 101], ['add', 5, 105, 15], ['exec']]));
A.scenario('Until nothing is left', '4 calls', () => run([[1, 7, 5], [2, 8, 5]], [['exec'], ['edit', 7, 9], ['exec'], ['exec']]));
""",
        ),
    ],
)
