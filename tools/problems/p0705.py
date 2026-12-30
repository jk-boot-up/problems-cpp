"""705. Design HashSet"""

PROBLEM = dict(
    num=705,
    slug='design-hashset',
    title='Design HashSet',
    diff='Easy',
    topic='Design',
    spec=r"""
Design a hash set **without** any built-in hash table library: `add(key)`, `contains(key)`, `remove(key)` (removing a missing key does
nothing).

**Example**
```
add(1); add(2); contains(1) → true; contains(3) → false; add(2); contains(2) → true; remove(2); contains(2) → false
```

**Constraints**
* `0 <= key <= 10^6`; at most `10^4` calls.
""",
    test=r"""
TEST(example) {
    DesignHashSet s;
    s.add(1);
    s.add(2);
    expectTrue(s.contains(1));
    expectFalse(s.contains(3));
    s.add(2);
    expectTrue(s.contains(2));
    s.remove(2);
    expectFalse(s.contains(2));
    s.remove(42);
}

TEST(many) {
    DesignHashSet s;
    for (int k = 0; k < 3000; ++k) s.add(k * 32);
    for (int k = 0; k < 3000; ++k) expectTrue(s.contains(k * 32));
    expectFalse(s.contains(1));
}
""",
    versions=[
        dict(
            name='Unsorted list',
            idea='Keep all keys in one list and search it.',
            approach=r"""
**Simplest structure.** Each operation goes through the list. The last key fills the gap of a removed one, so nothing has to move.

* Time: **O(n)** — for each operation.
* Space: **O(n)** — the keys.
""",
            code=r"""
class DesignHashSet {
    std::vector<int> keys;

public:
    void add(int key) {
        if (find(key) < 0) keys.push_back(key);
    }

    void remove(int key) {
        int i = find(key);
        if (i < 0) return;
        keys[i] = keys.back();
        keys.pop_back();
    }

    bool contains(int key) { return find(key) >= 0; }

private:
    int find(int key) {
        int i = std::ssize(keys) - 1;
        while (i >= 0 && keys[i] != key) --i;
        return i;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  const K = []; A.step('The list is empty.', A.arr('keys', K)); for (const [o, k] of O) { const i = K.indexOf(k); if (o === 'add') { if (i < 0) K.push(k); A.step(i < 0 ? `add(${k}): not found, append it.` : `add(${k}): already there.`, A.arr('keys', K, { hl: { [i < 0 ? K.length - 1 : i]: i < 0 ? 'ok' : 'cur' } })); } else if (o === 'contains') A.step(`contains(${k}): ${i < 0 ? 'not found' : `found at ${i}`}.`, A.arr('keys', K, { hl: i < 0 ? {} : { [i]: 'ok' } }), A.text('Returned', i >= 0, i < 0 ? 'bad' : 'ok')); else if (i < 0) A.step(`remove(${k}): not found.`, A.arr('keys', K)); else { A.step(`remove(${k}): found at ${i}.`, A.arr('keys', K, { hl: { [i]: 'bad' } })); const l = K.pop(); if (i < K.length) K[i] = l; A.step(i < K.length ? `The last key ${l} fills the gap.` : 'It was the last key.', A.arr('keys', K, { hl: i < K.length ? { [i]: 'ok' } : {} })); } }
}
A.scenario('Add, check, remove', 'keys 1, 9, 17 and 2', () => run([['add', 1], ['add', 9], ['add', 17], ['add', 2], ['contains', 9], ['add', 17], ['remove', 9], ['contains', 9]]));
""",
        ),
        dict(
            name='Separate chaining with resizing',
            idea='Buckets of chained keys, indexed by a spread hash; double the bucket array when it gets crowded.',
            approach=r"""
**Buckets + chaining.** A power-of-two array of singly linked lists. `index = (h ^ h >> 16) & (capacity - 1)`. `add` prepends when the key is
absent and doubles the array once the number of keys exceeds 75% of the bucket count.

* Time: **O(1)** — average per operation.
* Space: **O(n)** — one node per key plus the buckets.
""",
            code=r"""
class DesignHashSet {
    struct Node {
        int key;
        std::unique_ptr<Node> next;  // every node owns the next one in its bucket
    };

    std::vector<std::unique_ptr<Node>> buckets{16};
    int size = 0;

    static std::size_t index(int key, std::size_t capacity) {
        const auto h = static_cast<std::uint32_t>(key);
        return (h ^ (h >> 16)) & (capacity - 1);
    }

public:
    void add(int key) {
        if (contains(key)) return;
        std::size_t i = index(key, buckets.size());
        buckets[i].reset(new Node{key, std::move(buckets[i])});
        if (++size > std::ssize(buckets) * 3 / 4) resize();
    }

    bool contains(int key) {
        for (Node* n = buckets[index(key, buckets.size())].get(); n != nullptr; n = n->next.get()) {
            if (n->key == key) return true;
        }
        return false;
    }

    void remove(int key) {
        // link is the pointer that leads to the current node: a bucket or some node's next
        for (std::unique_ptr<Node>* link = &buckets[index(key, buckets.size())]; *link != nullptr; link = &(*link)->next) {
            if ((*link)->key == key) {
                *link = std::move((*link)->next);  // frees the removed node
                --size;
                return;
            }
        }
    }

private:
    void resize() {
        std::vector<std::unique_ptr<Node>> old(buckets.size() * 2);
        std::swap(old, buckets);
        for (std::unique_ptr<Node>& head : old) {
            while (head != nullptr) {
                std::unique_ptr<Node> n = std::move(head);
                head = std::move(n->next);
                std::unique_ptr<Node>& bucket = buckets[index(n->key, buckets.size())];
                n->next = std::move(bucket);
                bucket = std::move(n);
            }
        }
    }
};
""",
            trace=r"""
A.scenario('Add, check, remove', 'add 1, 9, 17, 2 · contains 9 · remove 9', () => {
  const s = new Set();
  const view = (msg, hl) => A.step(msg, A.hashTable('buckets', s, { capacity: 8, hl }));
  view('8 buckets. A key lands in bucket (hash ^ hash >> 16) & 7; colliding keys are chained.');
  for (const k of [1, 9, 17, 2]) { s.add(k); view(`add(${k}): bucket ${k & 7}.`, k); }
  view('contains(9): walk bucket 1’s chain until 9 is found.', 9);
  s.delete(9); view('remove(9): unlink its node from the chain.');
});
""",
        ),
        dict(
            name='One bit per possible key',
            idea='Use the key itself as the position in a bit field.',
            approach=r"""
**Direct addressing.** The problem limits the keys to 0 … 1,000,000. One `long long` stores 64 keys, so about 125 KB are enough for all of them. No collisions, no resizing.

* Time: **O(1)** — one access per operation.
* Space: **O(R)** — one bit for each of the `R` possible keys, even if the set is empty.
""",
            code=r"""
class DesignHashSet {
    std::vector<long long> bits = std::vector<long long>(1'000'001 / 64 + 1);

public:
    void add(int key) { bits[key / 64] |= 1LL << (key % 64); }

    void remove(int key) { bits[key / 64] &= ~(1LL << (key % 64)); }

    bool contains(int key) { return ((bits[key / 64] >> (key % 64)) & 1) == 1; }
};
""",
            tc='1',
            sc='n',
            trace=r"""
function run(O) {
  const B = Array(4).fill(0).map(() => Array(8).fill(0)); const V = (h) => A.grid('bits, here 8 per word', B, { hl: h || {} }); A.step('All bits are 0.', V()); for (const [o, k] of O) { const r = k >> 3, c = k % 8, w = B[r][c]; if (o === 'add') B[r][c] = 1; if (o === 'remove') B[r][c] = 0; A.step(`${o}(${k}): word ${r}, bit ${c}${o === 'contains' ? ` is ${w}, so ${!!w}` : ` becomes ${B[r][c]}`}.`, V({ [`${r},${c}`]: o === 'remove' ? 'bad' : o === 'add' ? 'ok' : 'cur' })); } A.step('Every operation needs one access.', V());
}
A.scenario('Add, check, remove', 'keys 1, 9 and 17', () => run([['add', 1], ['add', 9], ['add', 17], ['contains', 9], ['remove', 9], ['contains', 9], ['contains', 17]]));
""",
        ),
    ],
)
