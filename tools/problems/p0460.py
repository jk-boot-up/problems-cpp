"""460. LFU Cache"""

PROBLEM = dict(
    num=460,
    slug='lfu-cache',
    title='LFU Cache',
    diff='Hard',
    topic='Design',
    spec=r"""
Design a cache with a fixed `capacity` that evicts the **least frequently used** key when full; ties go to the least recently used key.
`get` and `put` both count as a use, and each must run in O(1) average time.

**Example**
```
capacity = 2
put(1,1), put(2,2), get(1) → 1
put(3,3) evicts 2,  get(2) → -1, get(3) → 3
put(4,4) evicts 1,  get(1) → -1, get(3) → 3, get(4) → 4
```

**Constraints**
* `1 <= capacity <= 10^4`, up to `2 * 10^5` calls
""",
    test=r"""
TEST(examples) {
    LFUCache c(2);
    c.put(1, 1);
    c.put(2, 2);
    expectEqual(1, c.get(1));
    c.put(3, 3);
    expectEqual(-1, c.get(2));
    expectEqual(3, c.get(3));
    c.put(4, 4);
    expectEqual(-1, c.get(1));
    expectEqual(3, c.get(3));
    expectEqual(4, c.get(4));
    LFUCache one(1);
    one.put(5, 1);
    one.put(5, 2);
    expectEqual(2, one.get(5));
    one.put(6, 9);
    expectEqual(-1, one.get(5));
}
""",
    versions=[
        dict(
            name='Scan for the victim',
            idea='Store a count and a timestamp per key; when full, scan every key for the smallest (count, time).',
            approach=r"""
**Counters and a clock.** Each key stores its value, its use count and the time of its last use. Both operations are a map lookup, except
when the cache is full: then look at every key and drop the one with the smallest count, breaking ties by the oldest time.

* Time: **O(n)** — an evicting put scans all keys; get is O(1).
* Space: **O(n)** — one entry per key.
""",
            code=r"""
class LFUCache {
    struct Entry {
        int value;
        int count;
        int lastUse;
    };

    int capacity;
    MyHashMap<int, Entry> map;
    int clock = 0;

public:
    explicit LFUCache(int capacity) : capacity(capacity) {}

    int get(int key) {
        Entry* e = map.find(key);
        if (e == nullptr) return -1;
        ++e->count;
        e->lastUse = ++clock;
        return e->value;
    }

    void put(int key, int value) {
        if (Entry* e = map.find(key)) {
            e->value = value;
            ++e->count;
            e->lastUse = ++clock;
            return;
        }
        if (std::ssize(map) == capacity) {
            int victim = -1;
            const Entry* worst = nullptr;
            for (const auto& [k, e] : entries()) {
                if (worst == nullptr || e->count < worst->count ||
                    (e->count == worst->count && e->lastUse < worst->lastUse)) {
                    worst = e;
                    victim = k;
                }
            }
            map.erase(victim);
        }
        map.put(key, {value, 1, ++clock});
    }

private:
    std::vector<std::pair<int, const Entry*>> entries() const {
        std::vector<std::pair<int, const Entry*>> out;
        for (const auto& e : map) out.emplace_back(e.key, &e.value);
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(cap, ops) {
  const m = new Map(); let t = 0; const rows = () => [['key', 'value', 'count', 'last use'], ...[...m].map(([k, e]) => [k, ...e])];
  A.step(`Capacity ${cap}. Remember a count and a last-use time for every key.`, A.grid('cache', rows()));
  for (const [op, k, v] of ops) {
    if (m.has(k)) { const e = m.get(k); if (op === 'put') e[0] = v; e[1]++; e[2] = ++t; A.step(`${op}(${k}) uses key ${k}: its count is now ${e[1]}.`, A.grid('cache', rows())); }
    else if (op === 'get') A.step(`get(${k}): missing, return −1.`, A.grid('cache', rows()));
    else { if (m.size === cap) { const x = [...m].sort((p, q) => p[1][1] - q[1][1] || p[1][2] - q[1][2])[0][0], i = [...m.keys()].indexOf(x) + 1; A.step(`Full. Scan all ${cap} keys: ${x} has the smallest count and oldest use. Evict it.`, A.grid('cache', rows(), { hl: { [`${i},0`]: 'bad', [`${i},2`]: 'bad', [`${i},3`]: 'bad' } })); m.delete(x); } m.set(k, [v, 1, ++t]); A.step(`put(${k}, ${v}).`, A.grid('cache', rows())); }
  }
  A.step('It works, but every eviction looks at the whole cache.', A.grid('cache', rows()));
}
A.scenario('LeetCode example', 'capacity 2', () => run(2, [['put', 1, 1], ['put', 2, 2], ['get', 1], ['put', 3, 3], ['get', 2], ['get', 3], ['put', 4, 4], ['get', 1]]));
""",
        ),
        dict(
            name='Frequency buckets with doubly linked lists',
            idea='Group keys by use count; each count has its own recency list, and minFreq points at the list to evict from.',
            approach=r"""
**One recency list per count.** A hash map finds the node of a key. A second map goes from a use count to a doubly linked list of the nodes
with that count, newest first. Using a key moves its node from list `f` to list `f + 1`. If list `f` was the minimum and is now empty, the
minimum becomes `f + 1`. A new key always resets the minimum to 1. Eviction removes the tail of the `minFreq` list.

* Time: **O(1)** — every operation is a few map lookups and pointer changes.
* Space: **O(capacity)** — one node per key.
""",
            code=r"""
class LFUCache {
    struct Node {
        int key = 0;
        int value = 0;
        int freq = 1;
        Node* prev = nullptr;
        Node* next = nullptr;
    };

    /** A doubly linked list between two sentinels; the most recently used node is first. */
    struct Bucket {
        Node head;
        Node tail;
        int size = 0;

        Bucket() {
            head.next = &tail;
            tail.prev = &head;
        }

        void addFirst(Node* n) {
            n->next = head.next;
            n->prev = &head;
            head.next->prev = n;
            head.next = n;
            ++size;
        }

        void remove(Node* n) {
            n->prev->next = n->next;
            n->next->prev = n->prev;
            --size;
        }
    };

    int capacity;
    MyHashMap<int, Node> nodes;                       // owns the nodes; they keep their address while in the map
    MyHashMap<int, std::unique_ptr<Bucket>> buckets;  // frequency -> its nodes
    int minFreq = 0;

public:
    explicit LFUCache(int capacity) : capacity(capacity) {}

    // The nodes point to each other, so a copy would point into the original.
    LFUCache(const LFUCache&) = delete;
    LFUCache& operator=(const LFUCache&) = delete;

    int get(int key) {
        Node* n = nodes.find(key);
        if (n == nullptr) return -1;
        touch(n);
        return n->value;
    }

    void put(int key, int value) {
        Node* n = nodes.find(key);
        if (n != nullptr) {
            n->value = value;
            touch(n);
            return;
        }
        if (std::ssize(nodes) == capacity) {
            Bucket& b = bucket(minFreq);
            Node* victim = b.tail.prev;
            b.remove(victim);
            const int evicted = victim->key;
            nodes.erase(evicted);  // frees the node
        }
        n = &nodes[key];
        n->key = key;
        n->value = value;
        bucket(1).addFirst(n);
        minFreq = 1;
    }

private:
    void touch(Node* n) {
        Bucket& b = bucket(n->freq);
        b.remove(n);
        if (b.size == 0 && minFreq == n->freq) ++minFreq;
        ++n->freq;
        bucket(n->freq).addFirst(n);
    }

    /** The bucket of this frequency, created on first use. */
    Bucket& bucket(int freq) {
        std::unique_ptr<Bucket>& b = buckets[freq];
        if (b == nullptr) b = std::make_unique<Bucket>();
        return *b;
    }
};
""",
            trace=r"""
function run(cap, ops) {
  const val = new Map(), freq = new Map(), b = {}; let min = 0;
  const view = () => Object.entries(b).filter(([, l]) => l.length).map(([f, l]) => A.list(`used ${f}×${+f === min ? ' (minimum)' : ''}, newest first`, l.map(k => `${k}:${val.get(k)}`)));
  const touch = k => { const f = freq.get(k); b[f] = b[f].filter(x => x !== k); if (!b[f].length && min === f) min++; freq.set(k, f + 1); (b[f + 1] ||= []).unshift(k); };
  A.step(`Capacity ${cap}. Keys are grouped by how often they were used.`, A.vars({ capacity: cap }));
  for (const [op, k, v] of ops) {
    if (op === 'get') { if (!val.has(k)) A.step(`get(${k}): not in the cache, return −1.`, view(), A.text('Returned', -1, 'bad')); else { touch(k); A.step(`get(${k}) returns ${val.get(k)}. Its count rises to ${freq.get(k)}, so it moves to that list.`, view(), A.text('Returned', val.get(k), 'ok')); } }
    else if (val.has(k)) { val.set(k, v); touch(k); A.step(`put(${k}, ${v}) updates the value and counts as a use.`, view()); }
    else { let say = ''; if (val.size === cap) { const x = b[min].pop(); val.delete(x); freq.delete(x); say = `Full: evict ${x}, the oldest key in the minimum list. `; } val.set(k, v); freq.set(k, 1); (b[1] ||= []).unshift(k); min = 1; A.step(`${say}put(${k}, ${v}) starts with count 1.`, view()); }
  }
  A.step('Every call only touched a couple of pointers.', view());
}
A.scenario('LeetCode example', 'capacity 2', () => run(2, [['put', 1, 1], ['put', 2, 2], ['get', 1], ['put', 3, 3], ['get', 2], ['get', 3], ['put', 4, 4], ['get', 1], ['get', 3], ['get', 4]]));
A.scenario('Update counts as a use', 'capacity 2', () => run(2, [['put', 1, 1], ['put', 1, 5], ['put', 2, 2], ['put', 3, 3], ['get', 1], ['get', 2]]));
""",
        ),
    ],
)
