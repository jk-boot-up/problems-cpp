"""715. Range Module"""

PROBLEM = dict(
    num=715,
    slug='range-module',
    title='Range Module',
    diff='Hard',
    topic='Design',
    spec=r"""
Track half-open ranges of numbers: `addRange(l, r)` tracks `[l, r)`, `removeRange(l, r)` stops tracking it, and `queryRange(l, r)` returns whether every number in `[l, r)` is tracked.

**Example**
```
addRange(10, 20), removeRange(14, 16)
queryRange(10, 14) → true, queryRange(13, 15) → false, queryRange(16, 17) → true
```

**Constraints**
* `1 <= l < r <= 10^9`, up to `10^4` calls
""",
    test=r"""
TEST(examples) {
    RangeModule m;
    m.addRange(10, 20);
    m.removeRange(14, 16);
    expectTrue(m.queryRange(10, 14));
    expectFalse(m.queryRange(13, 15));
    expectTrue(m.queryRange(16, 17));
    m.addRange(14, 16);
    expectTrue(m.queryRange(10, 20));
    m.addRange(30, 40);
    m.addRange(15, 35);
    expectTrue(m.queryRange(10, 40));
    m.removeRange(5, 12);
    expectFalse(m.queryRange(11, 13));
    expectTrue(m.queryRange(12, 40));
    m.removeRange(1, 100);
    expectFalse(m.queryRange(20, 21));
}
""",
    versions=[
        dict(
            name='List of ranges',
            idea='Rebuild the sorted list of ranges for every change.',
            approach=r"""
**Linear scan.** To add, collect all overlapping ranges into one; to remove, split every range into the parts left and right of the hole.

* Time: **O(n)** — per call.
* Space: **O(n)** — the list.
""",
            code=r"""
class RangeModule {
    std::vector<std::vector<int>> ranges;

public:
    void addRange(int left, int right) {
        std::vector<std::vector<int>> next;
        for (const std::vector<int>& r : ranges) {
            if (r[1] < left || r[0] > right) next.push_back(r);
            else {
                left = std::min(left, r[0]);
                right = std::max(right, r[1]);
            }
        }
        next.push_back({left, right});
        ranges = std::move(next);
    }

    bool queryRange(int left, int right) {
        for (const std::vector<int>& r : ranges)
            if (r[0] <= left && right <= r[1]) return true;
        return false;
    }

    void removeRange(int left, int right) {
        std::vector<std::vector<int>> next;
        for (const std::vector<int>& r : ranges) {
            if (r[0] < std::min(r[1], left)) next.push_back({r[0], std::min(r[1], left)});
            if (std::max(r[0], right) < r[1]) next.push_back({std::max(r[0], right), r[1]});
        }
        ranges = std::move(next);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  let R = []; const N = r => `[${r[0]}, ${r[1]})`, V = hl => A.arr('ranges', R.map(N), { noIdx: true, hl: hl || {} }); A.step('Scan the whole list for each call.', V()); for (const [o, l, r] of O) { if (o === 'add') { const t = R.map((x, i) => i).filter(i => R[i][1] >= l && R[i][0] <= r); A.step(`add [${l}, ${r}): ${t.length} range${t.length === 1 ? '' : 's'} overlap or touch.`, V(Object.fromEntries(t.map(i => [i, 'cur'])))); const a = Math.min(l, ...t.map(i => R[i][0])), b = Math.max(r, ...t.map(i => R[i][1])); R = [...R.filter((_, i) => !t.includes(i)), [a, b]]; A.step(`Now ${N([a, b])} is in the list.`, V({ [R.length - 1]: 'ok' })); } else if (o === 'remove') { R = R.flatMap(([a, b]) => [[a, Math.min(b, l)], [Math.max(a, r), b]].filter(x => x[0] < x[1])); A.step(`remove [${l}, ${r}): keep the parts left and right of it.`, V()); } else { const k = R.findIndex(x => x[0] <= l && x[1] >= r); A.step(`query [${l}, ${r}): ${k >= 0}.`, V(k >= 0 ? { [k]: 'ok' } : {})); } }
}
A.scenario('Merge, then cut', '5 calls', () => run([['add', 1, 5], ['add', 8, 12], ['add', 4, 9], ['remove', 6, 7], ['query', 5, 8]]));
""",
        ),
        dict(
            name='Disjoint ranges in a sorted map',
            idea='Keep merged ranges sorted by start; each operation touches only the neighbours it overlaps.',
            approach=r"""
**std::map from start to end.** The stored ranges never touch. *Query*: the range with the largest start at most `l` must reach to `r`. *Add*: extend `l` and `r` by the overlapping or touching ranges and replace all of them by one. *Remove*: cut off what sticks out on both sides and delete the rest.

* Time: **O(k log n)** — per call, `k` ranges are replaced; each added range is deleted only once, so O(log n) on average.
* Space: **O(n)** — the ranges.
""",
            code=r"""
class RangeModule {
    std::map<int, int> ranges;  // left -> right

public:
    void addRange(int left, int right) {
        auto a = floor(left), b = floor(right);
        if (b != ranges.end()) right = std::max(right, b->second);
        if (a != ranges.end() && a->second >= left) left = a->first;
        ranges.erase(ranges.lower_bound(left), ranges.upper_bound(right));
        ranges[left] = right;
    }

    bool queryRange(int left, int right) {
        auto a = floor(left);
        return a != ranges.end() && a->second >= right;
    }

    void removeRange(int left, int right) {
        auto a = floor(left - 1), b = floor(right - 1);  // the last ranges that start before left and before right
        if (b != ranges.end() && b->second > right) ranges[right] = b->second;
        if (a != ranges.end() && a->second > left) a->second = left;
        ranges.erase(ranges.lower_bound(left), ranges.lower_bound(right));
    }

private:
    /** The last range that starts at or before x, or end(). */
    std::map<int, int>::iterator floor(int x) {
        auto it = ranges.upper_bound(x);
        return it == ranges.begin() ? ranges.end() : std::prev(it);
    }
};
""",
            trace=r"""
function run(O) {
  let R = []; const V = hl => A.arr('ranges', R.map(r => `[${r[0]}, ${r[1]})`), { noIdx: true, hl: hl || {} }); A.step('No range is tracked.', V()); for (const [o, l, r] of O) { if (o === 'add') { const t = R.filter(x => x[1] >= l && x[0] <= r), a = Math.min(l, ...t.map(x => x[0])), b = Math.max(r, ...t.map(x => x[1])); R = [...R.filter(x => !t.includes(x)), [a, b]].sort((x, y) => x[0] - y[0]); A.step(`add [${l}, ${r}): ${t.length ? `merge with ${t.length} range${t.length > 1 ? 's' : ''} to [${a}, ${b})` : 'a new range'}.`, V({ [R.findIndex(x => x[0] === a)]: 'ok' })); } else if (o === 'remove') { R = R.flatMap(([a, b]) => (b <= l || a >= r ? [[a, b]] : [[a, l], [r, b]].filter(x => x[0] < x[1]))); A.step(`remove [${l}, ${r}): cut it out of all ranges.`, V()); } else { const k = R.findIndex(x => x[0] <= l && x[1] >= r); A.step(`query [${l}, ${r}): ${k >= 0 ? 'inside one range' : 'no range covers it'}.`, V(k >= 0 ? { [k]: 'ok' } : {}), A.text('Result', k >= 0, k >= 0 ? 'ok' : 'bad')); } }
}
A.scenario('Cut a hole', 'add, remove, three queries', () => run([['add', 10, 20], ['remove', 14, 16], ['query', 10, 14], ['query', 13, 15], ['query', 16, 17]]));
A.scenario('Merge ranges', 'three ranges become one', () => run([['add', 1, 3], ['add', 6, 9], ['query', 2, 7], ['add', 3, 6], ['query', 2, 7]]));
""",
        ),
    ],
)
