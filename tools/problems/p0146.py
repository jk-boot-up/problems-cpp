"""146. LRU Cache"""

PROBLEM = dict(
    num=146,
    slug='lru-cache',
    title='LRU Cache',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Design a **Least Recently Used** cache with a fixed `capacity`:
* `int get(int key)`: return the value if the key exists, otherwise `-1`. A successful get marks the key as most recently used.
* `void put(int key, int value)`: insert or update the key. If this exceeds the capacity, evict the **least recently used** key.

Both operations must run in **O(1)** average time.

**Example**
```
LRUCache(2); put(1,1); put(2,2); get(1) → 1; put(3,3) evicts 2; get(2) → -1;
put(4,4) evicts 1; get(1) → -1; get(3) → 3; get(4) → 4
```

**Constraints**
* `1 <= capacity <= 3000`; at most `2 * 10^5` calls.
""",
    test=r"""
TEST(example) {
    LRUCache c(2);
    c.put(1, 1);
    c.put(2, 2);
    expectEqual(1, c.get(1));
    c.put(3, 3);
    expectEqual(-1, c.get(2));
    c.put(4, 4);
    expectEqual(-1, c.get(1));
    expectEqual(3, c.get(3));
    expectEqual(4, c.get(4));
}

TEST(updateRefreshesRecency) {
    LRUCache c(2);
    c.put(1, 1);
    c.put(2, 2);
    c.put(1, 10);
    c.put(3, 3);
    expectEqual(10, c.get(1));
    expectEqual(-1, c.get(2));
}
""",
    versions=[
        dict(
            name='List in order of use',
            idea='Keep all pairs in one list; the oldest one is at the front.',
            approach=r"""
**One simple structure.** Each entry is a pair of key and value. `get` and `put` search the list for the key and move the pair to the end, so the end is the most recently used one. If the list becomes too long, remove the first pair.

* Time: **O(capacity)** — per call, for the search and the removal inside the list.
* Space: **O(capacity)** — one pair per cached key.
""",
            code=r"""
class LRUCache {
    struct Entry {
        int key;
        int value;
    };

    int capacity;
    std::vector<Entry> entries;  // most recently used last

public:
    explicit LRUCache(int capacity) : capacity(capacity) {}

    int get(int key) {
        std::optional<Entry> entry = take(key);
        if (!entry) return -1;
        entries.push_back(*entry);
        return entry->value;
    }

    void put(int key, int value) {
        take(key);
        entries.push_back({key, value});
        if (std::ssize(entries) > capacity) entries.erase(entries.begin());
    }

private:
    /** Removes and returns the entry of key, if there is one. */
    std::optional<Entry> take(int key) {
        for (auto it = entries.begin(); it != entries.end(); ++it) {
            if (it->key != key) continue;
            Entry entry = *it;
            entries.erase(it);
            return entry;
        }
        return std::nullopt;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(cap, ops) {
  let L = []; const V = h => A.arr('entries, most recent last', L.map(e => `${e[0]}: ${e[1]}`), { noIdx: true, hl: h }); A.step(`The cache holds ${cap} pairs.`, V({}));
  for (const [k, v] of ops) { const i = L.findIndex(e => e[0] === k), old = i >= 0 ? L.splice(i, 1)[0] : null; if (v === undefined) { if (old) L.push(old); A.step(old ? `get ${k}: found after ${i + 1} step${i ? 's' : ''}, value ${old[1]}. Move it to the end.` : `get ${k}: not in the list, return -1.`, V(old ? { [L.length - 1]: 'ok' } : {})); continue; } L.push([k, v]); const o = L.length > cap ? L.shift() : null; A.step(`put ${k}: ${old ? 'replace the old pair' : 'append a new pair'}${o ? ` and remove the oldest key ${o[0]}` : ''}.`, V({ [L.length - 1]: 'cur' })); }
}
A.scenario('Capacity 2', 'put 1, put 2, get 1, put 3, get 2, put 4, get 1, get 3', () => run(2, [[1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3]]));
A.scenario('Overwriting a key', 'put 1, put 2, put 1, put 3, get 1', () => run(2, [[1, 1], [2, 2], [1, 10], [3, 3], [1]]));
""",
        ),
        dict(
            name='Hash map + doubly linked list',
            idea='A hash map finds nodes in O(1); a doubly linked list keeps them in recency order so the oldest is at the tail.',
            approach=r"""
**`MyHashMap<key, node>` + doubly linked list.** The list runs from most recent (after `head`) to least recent (before `tail`), with two
sentinel nodes so there are no null checks. `get` moves the node to the front. `put` updates or inserts at the front; if the size
exceeds capacity, remove the node before `tail` and delete its key from the map. The map stores pointers to the list nodes.

* Time: **O(1)** — average per operation: hash lookups plus constant pointer changes.
* Space: **O(capacity)** — one node and one map entry per cached key.
""",
            code=r"""
class LRUCache {
    struct Node {
        int key = 0;
        int value = 0;
        Node* prev = nullptr;
        Node* next = nullptr;
    };

    int capacity;
    MyHashMap<int, Node> nodes;  // owns the nodes; they keep their address for as long as they are in the map
    Node head;                   // sentinels
    Node tail;

public:
    explicit LRUCache(int capacity) : capacity(capacity) {
        head.next = &tail;
        tail.prev = &head;
    }

    // The nodes point to each other, so a copy would point into the original.
    LRUCache(const LRUCache&) = delete;
    LRUCache& operator=(const LRUCache&) = delete;

    int get(int key) {
        Node* n = nodes.find(key);
        if (n == nullptr) return -1;
        unlink(n);
        addFront(n);
        return n->value;
    }

    void put(int key, int value) {
        Node* n = nodes.find(key);
        if (n != nullptr) {
            n->value = value;
            unlink(n);
            addFront(n);
            return;
        }
        n = &nodes[key];
        n->key = key;
        n->value = value;
        addFront(n);
        if (std::ssize(nodes) > capacity) {
            Node* lru = tail.prev;
            unlink(lru);
            const int oldest = lru->key;
            nodes.erase(oldest);  // frees the node
        }
    }

private:
    void unlink(Node* n) {
        n->prev->next = n->next;
        n->next->prev = n->prev;
    }

    void addFront(Node* n) {
        n->next = head.next;
        n->prev = &head;
        head.next->prev = n;
        head.next = n;
    }
};
""",
            trace=r"""
A.scenario('Capacity 2', 'put 1, put 2, get 1, put 3, get 2, put 4, get 1, get 3', () => {
  const order = [], map = new Map(), cap = 2; // order[0] = most recent
  const view = (hl, msg) => A.step(msg, A.list('recency list (most → least recent)', order.map(k => `${k}:${map.get(k)}`), { hl, note: 'tail' }), A.hashTable('key → node (MyHashMap)', new Map(order.map(k => [k, `${k}:${map.get(k)}`]))));
  view({}, 'The list orders keys from most to least recently used; the map finds any node in O(1).');
  const touch = k => { order.splice(order.indexOf(k), 1); order.unshift(k); };
  const put = (k, v) => {
    if (map.has(k)) { map.set(k, v); touch(k); view({ 0: 'ok' }, `put(${k}, ${v}): the key exists, so update it and move it to the front.`); return; }
    map.set(k, v); order.unshift(k);
    if (order.length > cap) { const old = order[order.length - 1]; view({ 0: 'ok', [order.length - 1]: 'bad' }, `put(${k}, ${v}): insert at the front. That exceeds capacity ${cap}, so evict ${old}, the least recently used key.`); order.pop(); map.delete(old); view({ 0: 'ok' }, `${old} is gone from both the list and the map.`); }
    else view({ 0: 'ok' }, `put(${k}, ${v}): insert at the front.`);
  };
  const get = k => {
    if (!map.has(k)) { view({}, `get(${k}): not in the map, so return -1.`); return; }
    touch(k); view({ 0: 'cur' }, `get(${k}) returns ${map.get(k)} and moves ${k} to the front: it is now the most recent.`);
  };
  put(1, 1); put(2, 2); get(1); put(3, 3); get(2); put(4, 4); get(1); get(3);
});
""",
        ),
    ],
)
