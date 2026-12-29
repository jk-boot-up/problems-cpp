"""432. All O`one Data Structure"""

PROBLEM = dict(
    num=432,
    slug='all-oone-data-structure',
    title='All O`one Data Structure',
    diff='Hard',
    topic='Design',
    spec=r"""
Keep a count per string with `inc(key)`, `dec(key)` (a key at 0 disappears), `getMaxKey()` and `getMinKey()` (any such key, or `""`), each in O(1) average time.

**Example**
```
inc("hello"), inc("hello"), getMaxKey() → "hello", getMinKey() → "hello"
inc("leet"), getMaxKey() → "hello", getMinKey() → "leet"
```

**Constraints**
* up to `5 * 10^4` calls
""",
    test=r"""
TEST(examples) {
    AllOne a;
    expectEqual("", a.getMaxKey());
    a.inc("hello");
    a.inc("hello");
    expectEqual("hello", a.getMaxKey());
    expectEqual("hello", a.getMinKey());
    a.inc("leet");
    expectEqual("hello", a.getMaxKey());
    expectEqual("leet", a.getMinKey());
    a.dec("leet");
    expectEqual("hello", a.getMinKey());
    a.inc("x");
    a.inc("x");
    a.inc("x");
    a.dec("hello");
    expectEqual("x", a.getMaxKey());
    expectEqual("hello", a.getMinKey());
    a.dec("hello");
    a.dec("x");
    expectEqual("x", a.getMinKey());
}
""",
    versions=[
        dict(
            name='Hash map with a scan',
            idea='Keep only a map of counts and look at all keys to find the largest or smallest.',
            approach=r"""
**Count and search.** `inc` and `dec` change one number. The two getters scan every entry.

* Time: **O(n)** — per getter; updates are O(1).
* Space: **O(n)** — the map.
""",
            code=r"""
class AllOne {
    MyHashMap<std::string, int> count;

public:
    AllOne() {}

    void inc(const std::string& key) { ++count[key]; }

    void dec(const std::string& key) {
        if ((--count[key]) == 0) count.erase(key);
    }

    std::string getMaxKey() {
        std::string best = "";
        for (const std::string& k : count.keys())
            if (best.empty() || count.at(k) > count.at(best)) best = k;
        return best;
    }

    std::string getMinKey() {
        std::string best = "";
        for (const std::string& k : count.keys())
            if (best.empty() || count.at(k) < count.at(best)) best = k;
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(ops) {
  const c = new Map(); A.step('Only a map from key to count.', A.hashTable('counts', c));
  for (const [op, k] of ops) { if (op === 'inc') { c.set(k, (c.get(k) || 0) + 1); A.step(`inc("${k}").`, A.hashTable('counts', c, { hl: k })); } else if (op === 'dec') { c.set(k, c.get(k) - 1); if (!c.get(k)) c.delete(k); A.step(`dec("${k}").`, A.hashTable('counts', c)); } else { const e = [...c].sort((a, b) => a[1] - b[1]), r = op === 'max' ? e.at(-1)[0] : e[0][0]; A.step(`${op === 'max' ? 'getMaxKey' : 'getMinKey'} compares all ${c.size} key${c.size === 1 ? '' : 's'}: ${r}.`, A.hashTable('counts', c, { hl: r }), A.text('Returned', r, 'ok')); } }
}
A.scenario('LeetCode example', 'hello and leet', () => run([['inc', 'hello'], ['inc', 'hello'], ['max'], ['min'], ['inc', 'leet'], ['max'], ['min']]));
""",
        ),
        dict(
            name='Linked list of count buckets',
            idea='Counts change by one, so a key only ever moves to a neighbouring bucket in a sorted linked list.',
            approach=r"""
**Buckets in order.** A doubly linked list of buckets is sorted by count; each bucket holds the set of keys with that count, and a map finds the bucket of a key. `inc` moves the key to the next bucket,
creating it if its count is not exactly one higher; `dec` does the same to the left. Empty buckets are unlinked, so the ends of the list always hold
the minimum and the maximum.

* Time: **O(1)** — average, per call.
* Space: **O(n)** — keys and buckets.
""",
            code=r"""
class AllOne {
    /** A set that can hand out any one element in O(1): a list plus the position of each element. */
    struct KeySet {
        std::vector<std::string> items;
        MyHashMap<std::string, int> at;

        void add(const std::string& s) {
            at[s] = std::ssize(items);
            items.push_back(s);
        }

        void remove(const std::string& s) {
            int i = at.at(s);
            const std::string last = items.back();
            items[i] = last;
            at[last] = i;
            items.pop_back();
            at.erase(s);
        }
    };

    struct Bucket {
        int count;
        KeySet keys;
        Bucket* prev = nullptr;
        Bucket* next = nullptr;

        explicit Bucket(int count) : count(count) {}
    };

    Bucket* head = new Bucket(0);
    Bucket* tail = new Bucket(INT_MAX);
    MyHashMap<std::string, Bucket*> where;

public:
    AllOne() {
        head->next = tail;
        tail->prev = head;
    }

    void inc(const std::string& key) {
        Bucket* b = where.getOrDefault(key, head);
        move(key, b, b->next->count == b->count + 1 ? b->next : insertAfter(b, b->count + 1));
    }

    void dec(const std::string& key) {
        Bucket* b = where.at(key);
        if (b->count == 1) move(key, b, nullptr);
        else move(key, b, b->prev->count == b->count - 1 ? b->prev : insertAfter(b->prev, b->count - 1));
    }

    std::string getMaxKey() { return tail->prev == head ? "" : tail->prev->keys.items.front(); }

    std::string getMinKey() { return head->next == tail ? "" : head->next->keys.items.front(); }

private:
    void move(const std::string& key, Bucket* from, Bucket* to) {
        if (to == nullptr) {
            where.erase(key);
        } else {
            to->keys.add(key);
            where[key] = to;
        }
        if (from == head) return;
        from->keys.remove(key);
        if (from->keys.items.empty()) {
            from->prev->next = from->next;
            from->next->prev = from->prev;
            delete from;
        }
    }

    Bucket* insertAfter(Bucket* left, int count) {
        auto* b = new Bucket(count);
        b->prev = left;
        b->next = left->next;
        left->next->prev = b;
        left->next = b;
        return b;
    }
};
""",
            trace=r"""
function run(ops) {
  const c = {}; const V = h => { const g = {}; Object.entries(c).forEach(([k, n]) => (g[n] ||= []).push(k)); const K = Object.keys(g).map(Number).sort((a, b) => a - b); return A.list('buckets (count: keys)', K.map(n => `${n}: ${g[n].join(', ')}`), { hl: h ? { [K.indexOf(c[h])]: 'cur' } : {}, note: 'end' }); };
  A.step('Buckets are linked in order of count.', V());
  for (const [op, k] of ops) { if (op === 'inc') { c[k] = (c[k] || 0) + 1; A.step(`inc("${k}"): it moves to the bucket for ${c[k]}.`, V(k)); } else if (op === 'dec') { if (!--c[k]) delete c[k]; A.step(`dec("${k}"): ${c[k] ? `it moves back to bucket ${c[k]}` : 'its count is 0, so it disappears'}.`, V(c[k] ? k : null)); } else { const e = Object.entries(c).sort((a, b) => a[1] - b[1]), r = e.length ? (op === 'max' ? e.at(-1)[0] : e[0][0]) : '""'; A.step(`${op === 'max' ? 'getMaxKey: read the last bucket' : 'getMinKey: read the first bucket'}: ${r}.`, V(r), A.text('Returned', r, 'ok')); } }
}
A.scenario('LeetCode example', 'hello and leet', () => run([['inc', 'hello'], ['inc', 'hello'], ['max'], ['min'], ['inc', 'leet'], ['max'], ['min']]));
A.scenario('Counts go down again', 'three keys', () => run([['inc', 'a'], ['inc', 'b'], ['inc', 'b'], ['inc', 'c'], ['inc', 'c'], ['inc', 'c'], ['dec', 'c'], ['dec', 'a'], ['min'], ['max']]));
""",
        ),
    ],
)
