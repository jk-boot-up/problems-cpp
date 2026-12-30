"""690. Employee Importance"""

PROBLEM = dict(
    num=690,
    slug='employee-importance',
    title='Employee Importance',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
Every employee has an `id`, an `importance` and the ids of the direct subordinates. Return the total importance of the employee `id` and all direct and indirect subordinates.

**Example**
```
[[1,5,[2,3]],[2,3,[]],[3,3,[]]], id = 1 → 11
[[1,2,[5]],[5,-3,[]]], id = 5           → -3
```

**Constraints**
* up to `2000` employees; the ids are unique
""",
    test=r"""
static EmployeeImportance solution;

/* The employees live here, so nobody has to delete them; a deque never moves its elements. */
static std::deque<EmployeeImportance::Employee> staff;

static EmployeeImportance::Employee* employee(int id, int importance, const std::vector<int>& below) {
    return &staff.emplace_back(id, importance, below);
}

TEST(examples) {
    expectEqual(11, solution.getImportance({employee(1, 5, {2, 3}), employee(2, 3, {}), employee(3, 3, {})}, 1));
    expectEqual(-3, solution.getImportance({employee(1, 2, {5}), employee(5, -3, {})}, 5));
    expectEqual(10, solution.getImportance(
                        {employee(4, 4, {}), employee(1, 1, {2}), employee(3, 3, {4}), employee(2, 2, {3})}, 1));
}
""",
    versions=[
        dict(
            name='Search the list every time',
            idea='Look for each employee in the list and recurse.',
            approach=r"""
**Without a map.** Short, but each lookup may read the whole list.

* Time: **O(n²)** — a search per employee.
* Space: **O(n)** — recursion depth, if everybody leads one other.
""",
            code=r"""
class EmployeeImportance {
public:
    struct Employee {
        int id = 0;
        int importance = 0;
        std::vector<int> subordinates;

        Employee(int id, int importance, const std::vector<int>& subordinates)
            : id(id), importance(importance), subordinates(subordinates) {}
    };

    int getImportance(const std::vector<Employee*>& employees, int id) {
        int total = 0;
        for (Employee* e : employees) {
            if (e->id != id) continue;
            total = e->importance;
            for (int below : e->subordinates) total += getImportance(employees, below);
        }
        return total;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(E, id) {
  let c = 0; const L = E.map(e => `${e[0]}: ${e[1]}${e[2].length ? ` → ${e[2].join(', ')}` : ''}`), K = []; A.step('The list in the given order (id: importance → subordinates).', A.arr('employees', L)); const f = i => { const k = E.findIndex(e => e[0] === i); c += E.length; K.push(i); A.step(`Search ${i}: found at index ${k}.`, A.arr('employees', L, { hl: { [k]: 'cur' } }), A.stack('open calls', K), A.vars({ 'entries read': c })); const t = E[k][1] + E[k][2].reduce((s, b) => s + f(b), 0); A.step(`Employee ${i} with everybody below: ${t}.`, A.arr('employees', L, { hl: { [k]: 'ok' } }), A.stack('open calls', K), A.vars({ 'entries read': c })); K.pop(); return t; }; const r = f(id); A.step(`Total importance ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('A chain', 'id = 1', () => run([[4, 4, []], [1, 1, [2]], [3, 3, [4]], [2, 2, [3]]], 1));
""",
        ),
        dict(
            name='Map and queue',
            idea='Find employees by id in constant time and visit everybody below the given one.',
            approach=r"""
**Breadth-first search in a tree.** The list gives no direct access by id, so build a map first. Nobody has two leaders, therefore no marks for visited employees are needed.

* Time: **O(n)** — building the map and visiting each employee at most once.
* Space: **O(n)** — map and queue.
""",
            code=r"""
class EmployeeImportance {
public:
    struct Employee {
        int id;
        int importance;
        std::vector<int> subordinates;

        Employee(int id, int importance, const std::vector<int>& subordinates)
            : id(id), importance(importance), subordinates(subordinates) {}
    };

    int getImportance(const std::vector<Employee*>& employees, int id) {
        MyHashMap<int, Employee*> byId;
        for (Employee* e : employees) byId[e->id] = e;
        std::queue<int> queue;
        queue.push(id);
        int total = 0;
        while (!queue.empty()) {
            Employee* e = byId.at(queue.front());
            queue.pop();
            total += e->importance;
            for (int subordinate : e->subordinates) queue.push(subordinate);
        }
        return total;
    }
};
""",
            trace=r"""
function run(E, id) {
  const M = Object.fromEntries(E.map(e => [e[0], e])), N = E.map(([i, v, , x, y]) => ({ id: i, label: `${i}: ${v}`, x, y })), G = E.flatMap(e => e[2].map(b => [e[0], b])), q = [id], H = {}; let t = 0; A.step('Every node shows id and importance. The map finds employees by id.', A.graph('employees', N, G, { directed: true })); while (q.length) { const i = q.shift(); t += M[i][1]; q.push(...M[i][2]); A.step(`Employee ${i}: add ${M[i][1]}${M[i][2].length ? ` and queue ${M[i][2].join(', ')}` : ''}.`, A.graph('employees', N, G, { directed: true, hl: { ...H, [i]: 'cur' } }), A.arr('queue', q, { noIdx: true }), A.vars({ total: t })); H[i] = 'ok'; } A.step(`Total importance ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('From the top', 'id = 1', () => run([[1, 5, [2, 3], 170, 30], [2, 3, [4], 90, 110], [3, 3, [], 250, 110], [4, 7, [], 90, 195]], 1));
A.scenario('Part of the tree', 'id = 2', () => run([[1, 5, [2, 3], 170, 30], [2, 3, [4, 6], 90, 110], [3, 3, [], 250, 110], [4, 7, [], 40, 195], [6, -2, [], 140, 195]], 2));
""",
        ),
    ],
)
