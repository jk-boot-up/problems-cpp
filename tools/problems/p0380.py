"""380. Insert Delete GetRandom O(1)"""

PROBLEM = dict(
    num=380,
    slug='insert-delete-getrandom-o1',
    title='Insert Delete GetRandom O(1)',
    diff='Medium',
    topic='Array / String',
    spec=r"""
Implement `RandomizedSet`:
* `bool insert(int val)`: inserts `val` if absent. Returns `true` if it was inserted.
* `bool remove(int val)`: removes `val` if present. Returns `true` if it was removed.
* `int getRandom()`: returns a random element (the set is non-empty when called); each element must be equally likely.

Every operation must run in **average O(1)** time.

**Example**
```
insert(1) → true, remove(2) → false, insert(2) → true, getRandom() → 1 or 2,
remove(1) → true, insert(2) → false, getRandom() → 2
```

**Constraints**
* `-2^31 <= val <= 2^31 - 1`
* At most `2 * 10^5` calls in total.
""",
    test=r"""
TEST(exampleSequence) {
    RandomizedSet set;
    expectTrue(set.insert(1));
    expectFalse(set.remove(2));
    expectTrue(set.insert(2));
    int any = set.getRandom();
    expectTrue(any == 1 || any == 2);
    expectTrue(set.remove(1));
    expectFalse(set.insert(2));
    expectEqual(2, set.getRandom());
}

TEST(removeMiddleKeepsOthers) {
    RandomizedSet set(std::mt19937(1));
    for (int i = 0; i < 5; ++i) set.insert(i);
    expectTrue(set.remove(2));
    std::set<int> seen;
    for (int i = 0; i < 200; ++i) seen.insert(set.getRandom());
    expectEqual({0, 1, 3, 4}, seen);
}
""",
    versions=[
        dict(
            name='Only a list',
            idea='Search the list before each insertion and removal.',
            approach=r"""
**Without an index.** `getRandom` is fast, because a list has direct access. But finding a value takes a complete search. The hash map of the next version removes exactly this weakness.

* Time: **O(n)** — for `insert` and `remove`; `getRandom` takes O(1).
* Space: **O(n)** — the list.
""",
            code=r"""
class RandomizedSet {
    std::vector<int> values;
    std::mt19937 random;

public:
    explicit RandomizedSet(std::mt19937 random = std::mt19937(std::random_device{}())) : random(random) {}

    bool insert(int val) {
        if (std::find(values.begin(), values.end(), val) != values.end()) return false;
        values.push_back(val);
        return true;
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
  const L = []; A.step('The list is empty.', A.arr('values', L)); for (const [o, x] of ops) { if (o === 'random') { const i = Math.floor(L.length / 2); A.step(`getRandom: index ${i} was drawn, value ${L[i]}. Every index is equally likely.`, A.arr('values', L, { hl: { [i]: 'ok' } })); continue; } const i = L.indexOf(x), s = i < 0 ? L.length : i + 1; if (o === 'insert') { if (i < 0) L.push(x); A.step(i < 0 ? `insert ${x}: not found after ${s} comparison${s === 1 ? '' : 's'}, append it.` : `insert ${x}: already there, return false.`, A.arr('values', L, { hl: { [i < 0 ? L.length - 1 : i]: i < 0 ? 'ok' : 'bad' } })); } else { A.step(i < 0 ? `remove ${x}: not found, return false.` : `remove ${x}: found at ${i}. All values behind it move up.`, A.arr('values', L, { hl: { [i]: 'bad' } })); if (i >= 0) L.splice(i, 1); } } A.step('Final state.', A.arr('values', L));
}
A.scenario('Insert, remove, random', 'insert 10, 20, 30, 40 · remove 20 · getRandom', () => run([['insert', 10], ['insert', 20], ['insert', 30], ['insert', 40], ['remove', 20], ['random']]));
A.scenario('Duplicate and missing value', 'insert 1, 1 · remove 2, 1', () => run([['insert', 1], ['insert', 1], ['remove', 2], ['insert', 5], ['remove', 1]]));
""",
        ),
        dict(
            name='Array plus hash map',
            idea='An array gives O(1) random picks; a value→index map gives O(1) lookups; delete by swapping with the last element.',
            approach=r"""
**Array + hash map.** We use our own `MyHashMap` (bucket array + chaining). The list stores values so `getRandom` picks a random index. The map stores each value's index.
To remove `val`, move the **last** value into `val`'s slot, update that value's index, and drop the last slot. Nothing shifts.

* Time: **O(1)** — average per operation (hash map + array end operations).
* Space: **O(n)** — the list and the map each hold every stored value.
""",
            code=r"""
class RandomizedSet {
    std::vector<int> values;
    MyHashMap<int, int> indexOf;
    std::mt19937 random;

public:
    explicit RandomizedSet(std::mt19937 random = std::mt19937(std::random_device{}())) : random(random) {}

    bool insert(int val) {
        if (indexOf.contains(val)) {
            return false;
        }
        indexOf[val] = std::ssize(values);
        values.push_back(val);
        return true;
    }

    bool remove(int val) {
        std::optional<int> idx = indexOf.get(val);
        if (!idx.has_value()) {
            return false;
        }
        int last = values.back();
        values[*idx] = last;  // move the last value into the gap
        indexOf[last] = *idx;
        values.pop_back();
        indexOf.erase(val);
        return true;
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(random)]; }
};
""",
            trace=r"""
const vals = [], idx = new Map();
const view = (hl = {}) => [A.arr('values (vector)', vals, { hl }), A.hashTable('indexOf (MyHashMap)', idx)];
A.step('We keep values in an array for random access, and a map from each value to its index for constant-time lookups.', view());
function insert(v) {
  if (idx.has(v)) { A.step(`insert(${v}): ${v} is already in the map, so return false.`, view({ [idx.get(v)]: 'bad' })); return; }
  idx.set(v, vals.length); vals.push(v);
  A.step(`insert(${v}): append it at index ${vals.length - 1} and record that index in the map. Return true.`, view({ [vals.length - 1]: 'ok' }));
}
function remove(v) {
  if (!idx.has(v)) { A.step(`remove(${v}): ${v} is not in the map, so return false.`, view()); return; }
  const i = idx.get(v), last = vals[vals.length - 1];
  A.step(`remove(${v}): it sits at index ${i}. Instead of shifting, move the last value ${last} into that slot.`, view({ [i]: 'bad', [vals.length - 1]: 'sel' }));
  vals[i] = last; idx.set(last, i); vals.pop(); idx.delete(v);
  A.step(`Drop the last slot, update ${last}'s index to ${i}, and delete ${v} from the map. Return true. Nothing had to shift.`, view(i < vals.length ? { [i]: 'ok' } : {}));
}
A.scenario('Insert, remove, random', 'insert 10, 20, 30, 40 · remove 20 · getRandom', () => {
  [10, 20, 30, 40].forEach(insert); insert(20); remove(20); remove(99);
  A.step(`getRandom(): pick a random index between 0 and ${vals.length - 1}. Each of the ${vals.length} values is equally likely.`, view({ 1: 'cur' }), A.text('Picked', vals[1], 'ok'));
});
A.scenario('Remove the last element', 'insert 1, 2 · remove 2', () => { insert(1); insert(2); remove(2); });
""",
        ),
    ],
)
