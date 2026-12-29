"""1534. Count Good Triplets"""

PROBLEM = dict(
    num=1534,
    slug='count-good-triplets',
    title='Count Good Triplets',
    diff='Easy',
    topic='Enumeration',
    spec=r"""
Count the triples `i < j < k` with `|arr[i] - arr[j]| <= a`, `|arr[j] - arr[k]| <= b` and `|arr[i] - arr[k]| <= c`.

**Example**
```
[3,0,1,1,9,7], a = 7, b = 2, c = 3 → 4
[1,1,2,2,3], a = 0, b = 0, c = 1   → 0
```

**Constraints**
* `3 <= arr.length <= 100`, values and limits up to `1000`
""",
    test=r"""
static GoodTriplets solution;

TEST(examples) {
    expectEqual(4, solution.countGoodTriplets({3, 0, 1, 1, 9, 7}, 7, 2, 3));
    expectEqual(0, solution.countGoodTriplets({1, 1, 2, 2, 3}, 0, 0, 1));
    expectEqual(4, solution.countGoodTriplets({5, 5, 5, 5}, 0, 0, 0));
}
""",
    versions=[
        dict(
            name='Three loops',
            idea='Test all triples and leave early when the first two do not fit.',
            approach=r"""
**Brute force.** With 100 elements there are about 160 000 triples.

* Time: **O(n³)** — all triples.
* Space: **O(1)**
""",
            code=r"""
class GoodTriplets {
public:
    int countGoodTriplets(const std::vector<int>& arr, int a, int b, int c) {
        int total = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            for (int j = i + 1; j < std::ssize(arr); ++j) {
                if (std::abs(arr[i] - arr[j]) > a) continue;
                for (int k = j + 1; k < std::ssize(arr); ++k)
                    if (std::abs(arr[j] - arr[k]) <= b && std::abs(arr[i] - arr[k]) <= c) ++total;
            }
        }
        return total;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(r, a, b, c) {
  let t = 0; A.step('Test all triples.', A.arr('arr', r), A.vars({ a, b, c })); for (let i = 0; i < r.length; i++) for (let j = i + 1; j < r.length - 1; j++) { const p = Math.abs(r[i] - r[j]) <= a, K = []; if (p) for (let k = j + 1; k < r.length; k++) if (Math.abs(r[j] - r[k]) <= b && Math.abs(r[i] - r[k]) <= c) K.push(k); t += K.length; A.step(p ? `${r[i]}, ${r[j]}: ${K.length ? `${K.map(k => r[k]).join(', ')} complete${K.length === 1 ? 's' : ''} a triplet` : 'no third element fits'}.` : `${r[i]} and ${r[j]} differ too much.`, A.arr('arr', r, { hl: { [i]: p ? 'cur' : 'bad', [j]: p ? 'cur' : 'bad', ...Object.fromEntries(K.map(k => [k, 'ok'])) } }), A.vars({ total: t })); } A.step(`${t} good triplets.`, A.text('Result', t, 'ok'));
}
A.scenario('Four triplets', 'a = 7, b = 2, c = 3', () => run([3, 0, 1, 1, 9, 7], 7, 2, 3));
""",
        ),
        dict(
            name='Prefix counts for the first element',
            idea='For fixed j and k, the possible values of the first element form an interval.',
            approach=r"""
**Intersect two intervals.** `arr[i]` must lie in `[arr[j] - a, arr[j] + a]` and in `[arr[k] - c, arr[k] + c]`. `upTo[v]` tells how many earlier elements are at most `v`, so the number in the intersection is one subtraction. After each `j`, add `arr[j]` to the table.

* Time: **O(n² + n · V)** — all pairs, plus an update of the table with `V = 1000` values per element.
* Space: **O(V)** — the table.
""",
            code=r"""
class GoodTriplets {
public:
    int countGoodTriplets(const std::vector<int>& arr, int a, int b, int c) {
        int max = 1000, total = 0;
        std::vector<int> upTo(max + 2);  // upTo[v + 1]: earlier elements with a value of at most v
        for (int j = 0; j < std::ssize(arr); ++j) {
            for (int k = j + 1; k < std::ssize(arr); ++k) {
                if (std::abs(arr[j] - arr[k]) > b) continue;
                int low = std::max(0, std::max(arr[j] - a, arr[k] - c));
                int high = std::min(max, std::min(arr[j] + a, arr[k] + c));
                if (low <= high) total += upTo[high + 1] - upTo[low];
            }
            for (int v = arr[j]; v <= max; ++v) ++upTo[v + 1];
        }
        return total;
    }
};
""",
            trace=r"""
function run(r, a, b, c) {
  let t = 0; A.step('Fix the middle and the last element.', A.arr('arr', r), A.vars({ a, b, c })); for (let j = 1; j < r.length; j++) for (let k = j + 1; k < r.length; k++) { const o = Math.abs(r[j] - r[k]) <= b; if (!o) { A.step(`${r[j]} and ${r[k]} differ by more than ${b}.`, A.arr('arr', r, { hl: { [j]: 'bad', [k]: 'bad' } }), A.vars({ total: t })); continue; } const l = Math.max(0, r[j] - a, r[k] - c), h = Math.min(r[j] + a, r[k] + c), I = r.flatMap((x, i) => (i < j && x >= l && x <= h ? [i] : [])); t += I.length; A.step(`${r[j]} and ${r[k]}: the first must be from ${l} to ${h}, ${I.length} earlier element${I.length === 1 ? '' : 's'}.`, A.arr('arr', r, { hl: { [j]: 'cur', [k]: 'cur', ...Object.fromEntries(I.map(i => [i, 'ok'])) } }), A.vars({ total: t })); } A.step(`${t} good triplets.`, A.text('Result', t, 'ok'));
}
A.scenario('Four triplets', 'a = 7, b = 2, c = 3', () => run([3, 0, 1, 1, 9, 7], 7, 2, 3));
""",
        ),
    ],
)
