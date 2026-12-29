"""841. Keys and Rooms"""

PROBLEM = dict(
    num=841,
    slug='keys-and-rooms',
    title='Keys and Rooms',
    diff='Medium',
    topic='Graph General',
    spec=r"""
There are `n` locked rooms except room 0. `rooms[i]` lists the keys found in room `i`. Return `true` if you can visit every room.

**Example**
```
[[1],[2],[3],[]]        → true
[[1,3],[3,0,1],[2],[0]] → false
```

**Constraints**
* `2 <= n <= 1000`
""",
    test=r"""
static KeysAndRooms solution;

TEST(examples) {
    expectTrue(solution.canVisitAllRooms({{1}, {2}, {3}, {}}));
    expectFalse(solution.canVisitAllRooms({{1, 3}, {3, 0, 1}, {2}, {0}}));
}
""",
    versions=[
        dict(
            name='Open doors until nothing changes',
            idea='Go through all open rooms again and again and collect their keys.',
            approach=r"""
**Repeated passes.** In each pass, every open room opens the rooms of its keys. If a pass opens nothing new, the state is final. Rooms are read again in each pass, although their keys do not change.

* Time: **O(n · (n + k))** — up to `n` passes over `n` rooms with `k` keys.
* Space: **O(n)** — one mark per room.
""",
            code=r"""
class KeysAndRooms {
public:
    bool canVisitAllRooms(const std::vector<std::vector<int>>& rooms) {
        std::vector<bool> open(rooms.size());
        open[0] = true;
        int count = 1, before = 0;
        while (count > before) {
            before = count;
            for (int room = 0; room < std::ssize(open); ++room) {
                if (!open[room]) continue;
                for (int key : rooms[room]) {
                    if (!open[key]) ++count;
                    open[key] = true;
                }
            }
        }
        return count == std::ssize(open);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(R) {
  const O = R.map(() => ''); O[0] = 'open'; const K = R.map(k => k.join(', ') || 'none'); const V = h => [A.arr('keys in each room', K, { hl: h }), A.arr('rooms', O, { hl: h })]; A.step('Only room 0 is open.', V({ 0: 'ok' })); let c = 1, b = 0, p = 0; while (c > b) { b = c; p++; for (let r = 0; r < R.length; r++) { if (!O[r]) continue; const N = R[r].filter(k => !O[k]); N.forEach(k => { if (!O[k]) c++; O[k] = 'open'; }); A.step(N.length ? `Pass ${p}, room ${r}: open ${N.join(' and ')}.` : `Pass ${p}, room ${r}: no new key.`, V({ ...Object.fromEntries(N.map(k => [k, 'ok'])), [r]: 'cur' }), A.vars({ open: c })); } } const o = c === R.length; A.step(o ? 'All rooms are open.' : `${R.length - c} room${R.length - c > 1 ? 's stay' : ' stays'} closed.`, V({}), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Keys against the direction', '[[2],[],[1]]', () => run([[2], [], [1]]));
A.scenario('One room stays closed', '[[1,3],[3,0,1],[2],[0]]', () => run([[1, 3], [3, 0, 1], [2], [0]]));
""",
        ),
        dict(
            name='DFS from room 0',
            idea='Rooms are nodes and keys are edges; DFS from room 0 and check that every room was reached.',
            approach=r"""
**Graph reachability.** DFS with a stack from room 0, marking rooms as visited; count visits.

* Time: **O(n + k)** — k is the total number of keys.
* Space: **O(n)** — visited flags and the stack.
""",
            code=r"""
class KeysAndRooms {
public:
    bool canVisitAllRooms(const std::vector<std::vector<int>>& rooms) {
        std::vector<bool> seen(rooms.size());
        std::stack<int> stack;
        stack.push(0);
        seen[0] = true;
        int visited = 1;
        while (!stack.empty()) {
            for (int key : rooms[takeTop(stack)]) {
                if (!seen[key]) {
                    seen[key] = true;
                    ++visited;
                    stack.push(key);
                }
            }
        }
        return visited == std::ssize(rooms);
    }
};
""",
            trace=r"""
function run(rooms) {
  const nodes = rooms.map((_, i) => ({ id: i, label: i })), edges = rooms.flatMap((ks, i) => ks.map(k => [i, k]));
  const seen = new Set([0]), st = [0];
  A.step('Each room is a node; each key is an arrow to the room it opens. Start in room 0.', A.graph('rooms', nodes, edges, { directed: true, hl: { 0: 'cur' } }));
  while (st.length) {
    const r = st.pop(), found = [];
    for (const k of rooms[r]) if (!seen.has(k)) { seen.add(k); st.push(k); found.push(k); }
    A.step(`Room ${r} has keys ${rooms[r].length ? rooms[r].join(', ') : 'none'}.${found.length ? ` New rooms opened: ${found.join(', ')}.` : ''}`, A.graph('rooms', nodes, edges, { directed: true, hl: Object.fromEntries([...seen].map(x => [x, x === r ? 'cur' : 'ok'])) }), A.stack('to explore', st));
  }
  const ok = seen.size === rooms.length;
  A.step(ok ? 'Every room was reached.' : `Room${rooms.length - seen.size > 1 ? 's' : ''} ${rooms.map((_, i) => i).filter(i => !seen.has(i)).join(', ')} stay locked.`, A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('All reachable', 'rooms = [[1],[2],[3],[]]', () => run([[1], [2], [3], []]));
A.scenario('One locked', 'rooms = [[1,3],[3,0,1],[2],[0]]', () => run([[1, 3], [3, 0, 1], [2], [0]]));
""",
        ),
    ],
)
