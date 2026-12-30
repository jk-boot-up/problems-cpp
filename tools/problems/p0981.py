"""981. Time Based Key-Value Store"""

PROBLEM = dict(
    num=981,
    slug='time-based-key-value-store',
    title='Time Based Key-Value Store',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Implement `TimeMap`:
* `set(key, value, timestamp)` stores a value; timestamps for set calls are strictly increasing;
* `get(key, timestamp)` returns the value set for `key` at the largest `timestamp_prev <= timestamp`, or `""` if none.

**Example**
```
set("foo","bar",1); get("foo",1) → "bar"; get("foo",3) → "bar";
set("foo","bar2",4); get("foo",4) → "bar2"; get("foo",5) → "bar2"
```

**Constraints**
* `1 <= timestamp <= 10^7`; at most `2 * 10^5` calls.
""",
    test=r"""
TEST(example) {
    TimeMap m;
    m.set("foo", "bar", 1);
    expectEqual("bar", m.get("foo", 1));
    expectEqual("bar", m.get("foo", 3));
    m.set("foo", "bar2", 4);
    expectEqual("bar2", m.get("foo", 4));
    expectEqual("bar2", m.get("foo", 5));
    expectEqual("", m.get("foo", 0));
    expectEqual("", m.get("missing", 9));
}
""",
    versions=[
        dict(
            name='Scan the entries of a key',
            idea='Store all entries of a key in a list and go through it from the end.',
            approach=r"""
**Linear search.** Timestamps arrive in ascending order, so the first entry from the end that is not too new is the answer. For keys with many entries, this can take long.

* Time: **O(n)** — for `get`; `set` takes O(1).
* Space: **O(n)** — all entries.
""",
            code=r"""
class TimeMap {
    struct Entry {
        int timestamp;
        std::string value;
    };

    MyHashMap<std::string, std::vector<Entry>> entries;

public:
    void set(const std::string& key, const std::string& value, int timestamp) {
        entries[key].push_back(Entry{timestamp, value});
    }

    std::string get(const std::string& key, int timestamp) {
        std::vector<Entry> list = entries.getOrDefault(key, {});
        for (int i = std::ssize(list) - 1; i >= 0; --i)
            if (list[i].timestamp <= timestamp) return list[i].value;
        return "";
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(E, Q) {
  const L = []; const V = h => A.arr('entries of "x"', L.map(([t, v]) => `${t}: ${v}`), { hl: h }); A.step('One list per key.', V({})); for (const [t, v] of E) { L.push([t, v]); A.step(`set at ${t}: append ${v}.`, V({ [L.length - 1]: 'cur' })); } for (const q of Q) { let i = L.length - 1; for (; i >= 0 && L[i][0] > q; i--) A.step(`get at ${q}: ${L[i][0]} is too new.`, V({ [i]: 'bad' })); A.step(i >= 0 ? `get at ${q}: ${L[i][0]} fits, return ${L[i][1]}.` : `get at ${q}: nothing is old enough, return "".`, V({ [i]: 'ok' })); }
}
A.scenario('One key, many times', 'set at 1, 4, 7, 10 · get at 5 and 0', () => run([[1, 'a'], [4, 'b'], [7, 'c'], [10, 'd']], [5, 0]));
""",
        ),
        dict(
            name='Hash map of sorted lists',
            idea="Keep each key's (timestamp, value) list in increasing time order; get binary-searches the latest timestamp ≤ t.",
            approach=r"""
**`MyHashMap<key, list>`.** Because timestamps only increase, appending keeps each list sorted. `get` binary-searches the last entry with
`time <= timestamp`.

* Time: **O(log n)** — per get (set is O(1) amortized).
* Space: **O(n)** — every stored value.
""",
            code=r"""
class TimeMap {
    struct Entry {
        int time;
        std::string value;
    };

    MyHashMap<std::string, std::vector<Entry>> map;

public:
    void set(const std::string& key, const std::string& value, int timestamp) {
        map[key].push_back(Entry{timestamp, value});
    }

    std::string get(const std::string& key, int timestamp) {
        const std::vector<Entry>* list = map.find(key);
        if (list == nullptr) return "";
        int lo = 0, hi = std::ssize(*list) - 1, found = -1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            if ((*list)[mid].time <= timestamp) {
                found = mid;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return found < 0 ? "" : (*list)[found].value;
    }
};
""",
            trace=r"""
A.scenario('One key, many times', 'set at 1, 4, 7, 10 · get at 5 and 0', () => {
  const list = [[1, 'a'], [4, 'b'], [7, 'c'], [10, 'd']], m = new Map([['foo', list.map(([t, v]) => `${t}:${v}`)]]);
  A.step('Each key maps to its (time, value) list. Times only increase, so every list stays sorted.', A.hashTable('key → list', m), A.arr('foo', list.map(([t, v]) => `${t}:${v}`)));
  for (const q of [5, 0]) {
    let lo = 0, hi = list.length - 1, f = -1;
    while (lo <= hi) { const mid = (lo + hi) >> 1; const ok = list[mid][0] <= q; A.step(`get(foo, ${q}): time ${list[mid][0]} is ${ok ? `≤ ${q}, a candidate; look right for a later one` : `> ${q}; look left`}.`, A.arr('foo', list.map(([t, v]) => `${t}:${v}`), { range: [lo, hi], hl: { [mid]: ok ? 'sel' : 'bad' } })); if (ok) { f = mid; lo = mid + 1; } else hi = mid - 1; }
    A.step(f < 0 ? `No time ≤ ${q}: return "".` : `The latest time ≤ ${q} is ${list[f][0]}: return "${list[f][1]}".`, A.arr('foo', list.map(([t, v]) => `${t}:${v}`), { hl: f >= 0 ? { [f]: 'ok' } : {} }), A.text(`get(foo, ${q})`, f < 0 ? '""' : list[f][1], f < 0 ? 'bad' : 'ok'));
  }
});
""",
        ),
    ],
)
