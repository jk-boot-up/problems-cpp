"""1095. Find in Mountain Array"""

PROBLEM = dict(
    num=1095,
    slug='find-in-mountain-array',
    title='Find in Mountain Array',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
A mountain array rises strictly to a peak and then falls strictly. It can only be read by `get(index)` and `length()`, with at most 100 calls of `get`. Return the smallest index with the value `target`, or -1.

**Example**
```
[1,2,3,4,5,3,1], target = 3 → 2
[0,1,2,4,2,1], target = 3   → -1
```

**Constraints**
* `3 <= length <= 10^4`
""",
    test=r"""
static FindInMountainArray solution;

static int find(int target, const std::vector<int>& values) {
    return solution.findInMountainArray(target, MountainArray(values));
}

TEST(examples) {
    expectEqual(2, find(3, {1, 2, 3, 4, 5, 3, 1}));
    expectEqual(-1, find(3, {0, 1, 2, 4, 2, 1}));
    expectEqual(3, find(9, {1, 3, 5, 9, 2}));
    expectEqual(4, find(2, {1, 3, 5, 9, 2}));
    expectEqual(0, find(1, {1, 5, 1}));
}
""",
    versions=[
        dict(
            name='Read from the left',
            idea='Go through the array until the target appears.',
            approach=r"""
**Linear search.** Correct, but with up to 10 000 calls of `get` it breaks the limit of 100.

* Time: **O(n)** — up to `n` calls.
* Space: **O(1)**
""",
            code=r"""
/** Given by LeetCode: the array can only be read through get() and length(). */
class MountainArray {
    std::vector<int> values;

public:
    explicit MountainArray(std::vector<int> values) : values(std::move(values)) {}

    int get(int index) const { return values.at(index); }

    int length() const { return std::ssize(values); }
};

class FindInMountainArray {
public:
    int findInMountainArray(int target, const MountainArray& mountainArr) {
        for (int i = 0; i < mountainArr.length(); ++i) {
            if (mountainArr.get(i) == target) return i;
        }
        return -1;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, t) {
  A.step(`Read from the left until ${t} appears.`, A.arr('mountain', a)); for (let i = 0; i < a.length; i++) { const o = a[i] === t; A.step(`${a[i]} ${o ? 'is the target' : 'is not the target'}.`, A.arr('mountain', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ 'calls of get': i + 1 })); if (o) { A.step(`Smallest index ${i}.`, A.text('Result', i, 'ok')); return; } } A.step('The target does not occur.', A.text('Result', -1, 'bad'));
}
A.scenario('Only on the falling side', 'target 6', () => run([2, 5, 9, 12, 8, 6, 4, 1], 6));
""",
        ),
        dict(
            name='Three binary searches',
            idea='Find the peak first, then search the rising and the falling side.',
            approach=r"""
**Peak, left, right.** Compare neighbours to find the peak: if `get(m) < get(m + 1)`, it lies to the right. Search the rising part up to the peak; only if the target is not there, search the falling part with the comparison reversed. This takes at most about 14 · 4 calls.

* Time: **O(log n)** — three binary searches.
* Space: **O(1)**
""",
            code=r"""
/** Given by LeetCode: the array can only be read through get() and length(). */
class MountainArray {
    std::vector<int> values;

public:
    explicit MountainArray(std::vector<int> values) : values(std::move(values)) {}

    int get(int index) const { return values.at(index); }

    int length() const { return std::ssize(values); }
};

class FindInMountainArray {
public:
    int findInMountainArray(int target, const MountainArray& mountainArr) {
        int lo = 0, hi = mountainArr.length() - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (mountainArr.get(mid) < mountainArr.get(mid + 1)) lo = mid + 1;
            else hi = mid;
        }
        int peak = lo, left = search(mountainArr, target, 0, peak, true);
        return left >= 0 ? left : search(mountainArr, target, peak, mountainArr.length() - 1, false);
    }

private:
    int search(const MountainArray& a, int target, int lo, int hi, bool rising) {
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi), value = a.get(mid);
            if (value == target) return mid;
            if ((value < target) == rising) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
};
""",
            trace=r"""
function run(a, t) {
  const n = a.length; let l = 0, h = n - 1, c = 0; A.step(`Look for ${t}. First find the peak.`, A.arr('mountain', a)); while (l < h) { const m = (l + h) >> 1, u = a[m] < a[m + 1]; c += 2; A.step(`${a[m]} ${u ? '<' : '>'} ${a[m + 1]}: the peak is ${u ? 'further right' : 'here or further left'}.`, A.arr('mountain', a, { range: [l, h], hl: { [m]: 'cur', [m + 1]: 'alt' } }), A.vars({ 'calls of get': c })); if (u) l = m + 1; else h = m; } const p = l; A.step(`Peak ${a[p]} at index ${p}.`, A.arr('mountain', a, { hl: { [p]: 'ok' } })); for (const [x, y, s] of [[0, p, 1], [p, n - 1, -1]]) { l = x; h = y; while (l <= h) { const m = (l + h) >> 1, d = s * (a[m] - t); c++; A.step(`${s > 0 ? 'Rising' : 'Falling'} side: ${a[m]} ${d === 0 ? 'is the target' : a[m] < t ? 'is too small' : 'is too large'}.`, A.arr('mountain', a, { range: [l, h], hl: { [m]: d ? 'cur' : 'ok' } }), A.vars({ 'calls of get': c })); if (!d) { A.step(`Smallest index ${m}.`, A.text('Result', m, 'ok')); return; } if (d < 0) l = m + 1; else h = m - 1; } } A.step('The target does not occur.', A.text('Result', -1, 'bad'));
}
A.scenario('Target on both sides', 'target 3', () => run([1, 2, 3, 4, 5, 3, 1], 3));
A.scenario('Only on the falling side', 'target 6', () => run([2, 5, 9, 12, 8, 6, 4, 1], 6));
""",
        ),
    ],
)
