"""381. Insert Delete GetRandom O(1) - Duplicates allowed"""

PROBLEM = dict(
    num=381,
    slug='insert-delete-getrandom-o1-duplicates-allowed',
    title='Insert Delete GetRandom O(1) - Duplicates allowed',
    diff='Hard',
    topic='Design',
    spec=r"""
Design a collection that may hold duplicates, with average O(1) `insert(val)` (true if `val` was not present), `remove(val)` (removes one copy; true if it was present) and `getRandom()` (each element equally likely, so more copies mean a higher chance).

**Example**
```
insert(1) → true, insert(1) → false, insert(2) → true
getRandom() → 1 with probability 2/3, remove(1) → true, getRandom() → 1 or 2
```

**Constraints**
* up to `2 * 10^5` calls
""",
    test=r"""
TEST(examples) {
    RandomizedCollection c;
    expectTrue(c.insert(1));
    expectFalse(c.insert(1));
    expectTrue(c.insert(2));
    int ones = 0;
    for (int i = 0; i < 3000; ++i)
        if (c.getRandom() == 1) ++ones;
    expectTrue(ones > 1700 && ones < 2300);
    expectTrue(c.remove(1));
    expectTrue(c.remove(1));
    expectFalse(c.remove(1));
    expectEqual(2, c.getRandom());
    expectTrue(c.insert(1));
    expectTrue(c.remove(2));
    expectEqual(1, c.getRandom());
}
""",
    versions=[
        dict(
            name='Plain list',
            idea='Append to a list and search it when removing.',
            approach=r"""
**Linear search.** `insert` and `remove` search the list for the value. `getRandom` is already fast.

* Time: **O(n)** — per insert or remove; `getRandom` is O(1).
* Space: **O(n)** — the list.
""",
            code=r"""
class RandomizedCollection {
    std::vector<int> values;
    std::mt19937 random{std::random_device{}()};

public:
    bool insert(int val) {
        bool isNew = std::find(values.begin(), values.end(), val) == values.end();
        values.push_back(val);
        return isNew;
    }

    bool remove(int val) {
        auto at = std::find(values.begin(), values.end(), val);
        if (at == values.end()) return false;
        values.erase(at);
        return true;
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(random)]; }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(ops) {
  const a = []; A.step('Only a list.', A.arr('values', a));
  for (const [op, v] of ops) { if (op === 'insert') { const n = !a.includes(v); a.push(v); A.step(`insert(${v}): search all, then append. Returns ${n}.`, A.arr('values', a, { hl: { [a.length - 1]: 'ok' } })); } else if (op === 'remove') { const i = a.indexOf(v); A.step(`remove(${v}): search from the left${i < 0 ? ', not found' : `, found at ${i}`}.`, A.arr('values', a, i < 0 ? {} : { range: [0, i], hl: { [i]: 'bad' } })); if (i >= 0) { a.splice(i, 1); A.step('Everything after it moves one place to the left.', A.arr('values', a)); } } else A.step(`getRandom(): any of ${a.length} positions.`, A.arr('values', a)); }
}
A.scenario('Remove from the middle', '4, 3, 4, 2', () => run([['insert', 4], ['insert', 3], ['insert', 4], ['insert', 2], ['remove', 3], ['remove', 4], ['random']]));
""",
        ),
        dict(
            name='List plus sets of positions',
            idea='Fill the hole of a removed value with the last element, and keep a set of positions for each value.',
            approach=r"""
**Swap with the last.** A list allows random access. For every value, a set stores all its positions. To remove, take any position of the value, move the last element there, and update that element's position set; then drop the list's end.

* Time: **O(1)** — average, per call.
* Space: **O(n)** — list and positions.
""",
            code=r"""
class RandomizedCollection {
    std::vector<int> values;
    MyHashMap<int, MyHashSet<int>> positions;
    std::mt19937 random{std::random_device{}()};

public:
    bool insert(int val) {
        MyHashSet<int>& at = positions[val];
        at.insert(std::ssize(values));
        values.push_back(val);
        return at.size() == 1;
    }

    bool remove(int val) {
        MyHashSet<int>* at = positions.find(val);
        if (at == nullptr) return false;
        int hole = *at->begin(), end = std::ssize(values) - 1, last = values[end];
        at->erase(hole);
        if (hole != end) {
            values[hole] = last;
            positions.at(last).erase(end);
            positions.at(last).insert(hole);
        }
        values.pop_back();
        if (at->empty()) positions.erase(val);
        return true;
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(random)]; }
};
""",
            trace=r"""
function run(ops) {
  const a = [], P = {}; const V = hl => [A.arr('values', a, { hl }), A.map('positions', Object.fromEntries(Object.entries(P).map(([k, s]) => [k, [...s]])))]; A.step('A list for random access, and the positions of every value.', V({}));
  for (const [op, v] of ops) {
    if (op === 'insert') { (P[v] ||= new Set()).add(a.length); a.push(v); A.step(`insert(${v}): append it at position ${a.length - 1}. Returns ${P[v].size === 1}.`, V({ [a.length - 1]: 'ok' })); }
    else if (op === 'remove') { if (!P[v]) { A.step(`remove(${v}): not present, returns false.`, V({})); continue; } const h = [...P[v]][0], e = a.length - 1; A.step(`remove(${v}): one copy is at position ${h}.`, V({ [h]: 'bad', ...(h === e ? {} : { [e]: 'cur' }) })); P[v].delete(h); if (h !== e) { a[h] = a[e]; P[a[h]].delete(e); P[a[h]].add(h); } a.pop(); if (!P[v].size) delete P[v]; A.step(h === e ? 'It is the last element: just drop it.' : `Move the last element, ${a[h]}, into the hole and drop the end.`, V(h < a.length ? { [h]: 'ok' } : {})); }
    else A.step(`getRandom(): choose any of the ${a.length} positions; each has chance 1/${a.length}.`, V(Object.fromEntries(a.map((_, i) => [i, 'alt']))));
  }
}
A.scenario('Duplicates', '1, 1, 2', () => run([['insert', 1], ['insert', 1], ['insert', 2], ['random'], ['remove', 1], ['random']]));
A.scenario('Remove from the middle', '4, 3, 4, 2', () => run([['insert', 4], ['insert', 3], ['insert', 4], ['insert', 2], ['remove', 3], ['remove', 4], ['remove', 9]]));
""",
        ),
    ],
)
