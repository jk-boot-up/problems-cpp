"""706. Design HashMap"""

PROBLEM = dict(
    num=706,
    slug='design-hashmap',
    title='Design HashMap',
    diff='Easy',
    topic='Design',
    spec=r"""
Design a hash map **without** any built-in hash table library:
* `put(key, value)`: insert or update;
* `get(key)`: the value, or `-1` if the key is absent;
* `remove(key)`.

**Example**
```
put(1,1); put(2,2); get(1) → 1; get(3) → -1; put(2,1); get(2) → 1; remove(2); get(2) → -1
```

**Constraints**
* `0 <= key, value <= 10^6`; at most `10^4` calls.
""",
    test=r"""
TEST(example) {
    DesignHashMap m;
    m.put(1, 1);
    m.put(2, 2);
    expectEqual(1, m.get(1));
    expectEqual(-1, m.get(3));
    m.put(2, 1);
    expectEqual(1, m.get(2));
    m.remove(2);
    expectEqual(-1, m.get(2));
}

TEST(manyKeysAndCollisions) {
    DesignHashMap m;
    for (int k = 0; k < 5000; ++k) m.put(k * 16, k);
    for (int k = 0; k < 5000; ++k) expectEqual(k, m.get(k * 16));
    for (int k = 0; k < 5000; k += 2) m.remove(k * 16);
    expectEqual(-1, m.get(0));
    expectEqual(1, m.get(16));
}
""",
    versions=[
        dict(
            name='Array with all keys',
            idea='The key is the index, and -1 means that it is absent.',
            approach=r"""
**Direct addressing.** Keys go up to 10⁶, so one array with a place for each possible key is enough. There are no collisions and no hash function, but the array has its full size even for a single entry.

* Time: **O(1)** — for every method.
* Space: **O(R)** — `R` is the number of possible keys.
""",
            code=r"""
class DesignHashMap {
    std::vector<int> values = std::vector<int>(1'000'001);

public:
    DesignHashMap() { std::fill(values.begin(), values.end(), -1); }

    void put(int key, int value) { values[key] = value; }

    int get(int key) { return values[key]; }

    void remove(int key) { values[key] = -1; }
};
""",
            tc='1',
            sc='n',
            trace=r"""
function run(O) {
  const a = new Array(10).fill(-1), V = h => A.arr('values (first 10 of 1,000,001)', a, { hl: h }); A.step('Every key has its own place.', V({})); for (const [o, k, v] of O) { if (o === 'put') { const u = a[k] >= 0; a[k] = v; A.step(`put ${k}: ${u ? 'overwrite with' : 'write'} ${v}.`, V({ [k]: 'ok' })); } else if (o === 'get') A.step(`get ${k}: ${a[k] < 0 ? 'absent, return -1' : `return ${a[k]}`}.`, V({ [k]: a[k] < 0 ? 'bad' : 'cur' })); else { a[k] = -1; A.step(`remove ${k}: write -1.`, V({ [k]: 'bad' })); } }
}
A.scenario('Write, read, remove', 'keys 1 to 7', () => run([['put', 1, 10], ['put', 7, 70], ['get', 1], ['get', 3], ['put', 7, 77], ['get', 7], ['remove', 1], ['get', 1]]));
""",
        ),
        dict(
            name='Separate chaining with resizing',
            idea="An array of buckets indexed by a hash of the key; colliding keys share a bucket's linked list; grow when it gets crowded.",
            approach=r"""
**Buckets + chaining.** Keys are spread with `h ^ (h >> 16)` and masked to a power-of-two bucket count. Each bucket holds a singly linked
list of `(key, value)` nodes. When the number of entries exceeds 75% of the bucket count, double the array and re-insert every node, which
keeps chains short.

* Time: **O(1)** — average per operation.
* Space: **O(n)** — one node per key plus the bucket array.
""",
            code=r"""
class DesignHashMap {
    struct Node {
        int key;
        int value;
        std::unique_ptr<Node> next;  // every node owns the next one in its bucket
    };

    std::vector<std::unique_ptr<Node>> buckets{16};
    int size = 0;

    static std::size_t index(int key, std::size_t capacity) {
        const auto h = static_cast<std::uint32_t>(key);
        return (h ^ (h >> 16)) & (capacity - 1);
    }

public:
    void put(int key, int value) {
        std::size_t i = index(key, buckets.size());
        for (Node* n = buckets[i].get(); n != nullptr; n = n->next.get()) {
            if (n->key == key) {
                n->value = value;
                return;
            }
        }
        buckets[i].reset(new Node{key, value, std::move(buckets[i])});
        if (++size > std::ssize(buckets) * 3 / 4) resize();
    }

    int get(int key) {
        for (Node* n = buckets[index(key, buckets.size())].get(); n != nullptr; n = n->next.get()) {
            if (n->key == key) return n->value;
        }
        return -1;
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
A.scenario('Collisions and growth', 'put 1, 9, 17, 2 · get 9 · remove 9 · then grow', () => {
  const m = new Map();
  const view = (msg, hl) => A.step(msg, A.hashTable('buckets', m, { capacity: 8, hl }));
  view('An array of 8 buckets. A key goes to bucket (hash ^ hash >> 16) & 7, which for small ints is key mod 8.');
  for (const [k, v] of [[1, 10], [9, 90], [17, 170], [2, 20]]) { m.set(k, v); view(`put(${k}, ${v}): bucket ${k & 7}.${[1, 9, 17].includes(k) && k !== 1 ? ' That bucket already holds a key, so the new node is chained in front.' : ''}`, k); }
  view('get(9): go to bucket 1 and walk its chain until key 9 is found: 90.', 9);
  m.delete(9); view('remove(9): unlink its node from bucket 1’s chain.');
  for (const k of [3, 4, 5, 6]) m.set(k, k * 10);
  view('More than 75% of 8 buckets are used (7 entries > 6), so the array doubles to 16 buckets and every key is re-bucketed.');
});
""",
        ),
    ],
)
