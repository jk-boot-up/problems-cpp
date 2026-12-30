"""1146. Snapshot Array"""

PROBLEM = dict(
    num=1146,
    slug='snapshot-array',
    title='Snapshot Array',
    diff='Medium',
    topic='Design',
    spec=r"""
Implement an array of the given `length`, all zeros at first, with `set(index, val)`, `snap()` which returns the id of the snapshot just taken
(0, 1, 2, …), and `get(index, snap_id)` which returns the value the index had in that snapshot.

**Example**
```
length = 3: set(0,5), snap() → 0, set(0,6), get(0,0) → 5
```

**Constraints**
* `1 <= length <= 5 * 10^4`, up to `5 * 10^4` calls
""",
    test=r"""
TEST(examples) {
    SnapshotArray a(3);
    a.set(0, 5);
    expectEqual(0, a.snap());
    a.set(0, 6);
    expectEqual(5, a.get(0, 0));
    expectEqual(1, a.snap());
    expectEqual(2, a.snap());
    a.set(0, 9);
    expectEqual(6, a.get(0, 2));
    expectEqual(0, a.get(1, 2));
    expectEqual(3, a.snap());
    expectEqual(9, a.get(0, 3));
}
""",
    versions=[
        dict(
            name='Copy the array on every snap',
            idea='Take a full copy of the array each time; reading a snapshot is then a direct lookup.',
            approach=r"""
**Full copies.** `snap()` clones the whole array into a list. Simple and fast to read, but `k` snapshots of a long array store `k · length` numbers even
if nothing changed.

* Time: **O(length)** — per snap; set and get are O(1).
* Space: **O(length · snaps)** — one copy each.
""",
            code=r"""
class SnapshotArray {
    std::vector<int> current;
    std::vector<std::vector<int>> copies;

public:
    explicit SnapshotArray(int length) { current = std::vector<int>(length); }

    void set(int index, int val) { current[index] = val; }

    int snap() {
        copies.push_back(current);
        return std::ssize(copies) - 1;
    }

    int get(int index, int snap_id) { return copies[snap_id][index]; }
};
""",
            tc='n',
            sc='n2',
            trace=r"""
function run(n, ops) {
  const cur = new Array(n).fill(0), c = []; const V = hl => [A.arr('current', cur), A.grid('copies (row = snap id)', c.length ? c : [['none']], { hl })];
  A.step('Work on one array and copy it at every snapshot.', V());
  for (const [op, a, b] of ops) { if (op === 'set') { cur[a] = b; A.step(`set(${a}, ${b}).`, V()); } else if (op === 'snap') { c.push(cur.slice()); A.step(`snap() copies all ${n} values and returns ${c.length - 1}.`, V()); } else A.step(`get(${a}, ${b}) reads copy ${b}: ${c[b][a]}.`, V({ [`${b},${a}`]: 'ok' })); }
}
A.scenario('LeetCode example', 'length 3', () => run(3, [['set', 0, 5], ['snap'], ['set', 0, 6], ['get', 0, 0]]));
""",
        ),
        dict(
            name='History per index with binary search',
            idea='Save only what changes: each index keeps its own list of (snapshot id, value) and reads binary search it.',
            approach=r"""
**Versions per index.** Setting a value appends `(current snap id, value)` to that index's history, or overwrites the last entry if it belongs to the
same snapshot. A snapshot only increments a counter. To read, find the last entry whose id is at most `snap_id`.

* Time: **O(log s)** — a get over `s` saved versions; set and snap are O(1).
* Space: **O(length + sets)** — only changes are stored.
""",
            code=r"""
class SnapshotArray {
    struct Version {
        int snapId;
        int value;
    };

    std::vector<std::vector<Version>> history;
    int snapId = 0;

public:
    explicit SnapshotArray(int length) : history(length, {{0, 0}}) {}

    void set(int index, int val) {
        Version& last = history[index].back();
        if (last.snapId == snapId) last.value = val;
        else history[index].push_back({snapId, val});
    }

    int snap() { return snapId++; }

    int get(int index, int snap_id) {
        const std::vector<Version>& h = history[index];
        int lo = 0, hi = std::ssize(h) - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (h[mid].snapId <= snap_id) lo = mid;
            else hi = mid - 1;
        }
        return h[lo].value;
    }
};
""",
            trace=r"""
function run(n, ops) {
  const h = Array.from({ length: n }, () => [[0, 0]]); let id = 0; const V = (r, c) => A.grid('history: snap id → value (row = index)', h.map((l, i) => [`[${i}]`, ...l.map(([s, v]) => `${s} → ${v}`)]), { hl: r === undefined ? {} : { [`${r},${c + 1}`]: 'ok' } });
  A.step('Every index starts with value 0 at snapshot 0.', V(), A.vars({ snapId: id }));
  for (const [op, a, b] of ops) {
    if (op === 'set') { const l = h[a].at(-1); if (l[0] === id) l[1] = b; else h[a].push([id, b]); A.step(`set(${a}, ${b}): record it for snapshot ${id}.`, V(a, h[a].length - 1), A.vars({ snapId: id })); }
    else if (op === 'snap') { id++; A.step(`snap() returns ${id - 1}. Nothing is copied.`, V(), A.vars({ snapId: id })); }
    else { let k = 0; h[a].forEach((e, i) => { if (e[0] <= b) k = i; }); A.step(`get(${a}, ${b}): the last version with id at most ${b} holds ${h[a][k][1]}.`, V(a, k), A.text('Returned', h[a][k][1], 'ok')); }
  }
}
A.scenario('LeetCode example', 'length 3', () => run(3, [['set', 0, 5], ['snap'], ['set', 0, 6], ['get', 0, 0]]));
A.scenario('Unchanged between snapshots', 'length 2', () => run(2, [['set', 1, 7], ['snap'], ['snap'], ['snap'], ['set', 1, 8], ['get', 1, 2], ['get', 0, 1]]));
""",
        ),
    ],
)
