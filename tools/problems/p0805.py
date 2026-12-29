"""805. Split Array With Same Average"""

PROBLEM = dict(
    num=805,
    slug='split-array-with-same-average',
    title='Split Array With Same Average',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Split `nums` into two non-empty arrays with the same average. Return whether this is possible.

**Example**
```
[1,2,3,4,5,6,7,8] → true   ([1,4,5,8] and [2,3,6,7])
[3,1]             → false
```

**Constraints**
* `1 <= nums.length <= 30`, `0 <= nums[i] <= 10^4`
""",
    test=r"""
static SplitSameAverage solution;

TEST(examples) {
    expectTrue(solution.splitArraySameAverage({1, 2, 3, 4, 5, 6, 7, 8}));
    expectFalse(solution.splitArraySameAverage({3, 1}));
    expectFalse(solution.splitArraySameAverage({5}));
    expectTrue(solution.splitArraySameAverage({5, 3, 11, 19, 2}));
    expectFalse(solution.splitArraySameAverage({0, 0, 1}));
    expectTrue(solution.splitArraySameAverage({0, 0}));
}
""",
    versions=[
        dict(
            name='Meet in the middle',
            idea='Shift the numbers so that the average is 0, and combine the subset sums of both halves.',
            approach=r"""
**Independent of the size of the numbers.** Replace `x` by `n · x - total`; now a part with sum 0 is wanted that is neither empty nor everything. List the sums of all subsets of the left half and look for the opposite of each sum of the right half. Taking all elements on both sides is excluded.

* Time: **O(2^(n/2))** — about 2 · 32768 subsets for 30 numbers.
* Space: **O(2^(n/2))** — the sums of the left half.
""",
            code=r"""
class SplitSameAverage {
public:
    bool splitArraySameAverage(const std::vector<int>& nums) {
        int n = std::ssize(nums), total = std::accumulate(nums.begin(), nums.end(), 0), half = n / 2;
        if (n == 1) return false;
        std::vector<int> a(n);
        for (int i = 0; i < n; ++i) a[i] = n * nums[i] - total;
        std::vector<int> left = sums({a.begin(), a.begin() + half}), right = sums({a.begin() + half, a.end()});
        MyHashSet<int> some;  // sums of the left half without the full one
        for (int m = 1; m < std::ssize(left) - 1; ++m) some.insert(left[m]);
        int all = left.back();
        if (some.contains(0) || all == 0) return true;
        for (int m = 1; m < std::ssize(right); ++m) {
            if (right[m] == 0 || some.contains(-right[m])) return true;
            if (right[m] == -all && m < std::ssize(right) - 1) return true;
        }
        return false;
    }

private:
    std::vector<int> sums(const std::vector<int>& a) {
        std::vector<int> sum(std::size_t{1} << a.size());
        for (unsigned m = 1; m < sum.size(); ++m) sum[m] = sum[m & (m - 1)] + a[std::countr_zero(m)];
        return sum;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(a) {
  const n = a.length, t = a.reduce((x, y) => x + y), b = a.map(x => n * x - t), h = n >> 1; A.step(`Replace each x by ${n} · x − ${t}. A part with the sum 0 is wanted.`, A.arr('nums', a), A.arr('shifted', b)); const S = v => [...Array(2 ** v.length).keys()].map(m => v.filter((_, i) => m >> i & 1)), sm = v => v.reduce((x, y) => x + y, 0); const L = S(b.slice(0, h)), R = S(b.slice(h)); A.step('Sums of all subsets of the left half.', A.arr('left half', b.slice(0, h)), A.arr('sums', L.map(sm))); A.step('Now take each subset of the right half.', A.arr('right half', b.slice(h))); for (const r of R) { const k = L.findIndex(l => sm(l) === -sm(r) && l.length + r.length > 0 && l.length + r.length < n); A.step(`Right sum ${sm(r)}: ${k < 0 ? 'nothing fits on the left' : `take ${L[k].length ? L[k].join(', ') : 'nothing'} on the left`}.`, A.arr('right part', r, { noIdx: true }), A.arr('left sums', L.map(sm), { hl: { [k]: 'ok' } })); if (k >= 0) { A.step('A part with the average of the whole array.', A.text('Result', true, 'ok')); return; } } A.step('No combination works.', A.text('Result', false, 'bad'));
}
A.scenario('Not possible', '[6,1,2,4]', () => run([6, 1, 2, 4]));
A.scenario('Possible', '[7,1,2,9,6]', () => run([7, 1, 2, 9, 6]));
""",
        ),
        dict(
            name='Subset sums with their sizes',
            idea='For each sum, one bit mask tells with how many elements it can be reached.',
            approach=r"""
**Same average as the whole.** Then `k` chosen elements must have the sum `total · k / n`. So it is a knapsack problem with sum and size. `sizes[s]` has bit `k` set if some `k` elements have the sum `s`. A new element `x` turns `sizes[s]` into `sizes[s + x]`, shifted by one place. In the end, check all sizes `k < n` for which the needed sum is a whole number.

* Time: **O(n · total)** — all sums for each element.
* Space: **O(total)** — one mask per sum.
""",
            code=r"""
class SplitSameAverage {
public:
    bool splitArraySameAverage(const std::vector<int>& nums) {
        int n = std::ssize(nums), total = 0;
        for (int x : nums) total += x;
        std::vector<int> sizes(total + 1);
        sizes[0] = 1;
        for (int x : nums)
            for (int s = total; s >= x; --s) sizes[s] |= sizes[s - x] << 1;
        for (int k = 1; k < n; ++k)
            if (total * k % n == 0 && ((sizes[total * k / n] >> k) & 1) == 1) return true;
        return false;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, t = a.reduce((x, y) => x + y), M = [...Array(t + 1)].map(() => new Set()); M[0].add(0); const V = h => A.arr('possible sizes by sum', M.map(s => [...s].sort().join(' ')), { hl: h }); A.step(`Total ${t}, ${n} elements.`, A.arr('nums', a), V({ 0: 'cur' })); a.forEach((x, i) => { const h = {}; for (let s = t; s >= x; s--) for (const k of [...M[s - x]]) if (!M[s].has(k + 1)) { M[s].add(k + 1); h[s] = 'ok'; } A.step(`Element ${x}: from each reachable sum to one that is ${x} higher, one element more.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), V(h)); }); for (let k = 1; k < n; k++) { const q = t * k / n, w = Number.isInteger(q), o = w && M[q].has(k); A.step(w ? `${k} element${k > 1 ? 's need' : ' needs'} the sum ${q}: ${o ? 'possible' : 'not possible'}.` : `${k} element${k > 1 ? 's' : ''}: ${t} · ${k} / ${n} is not a whole number.`, V(w ? { [q]: o ? 'ok' : 'bad' } : {})); if (o) { A.step('Both parts have the same average.', A.text('Result', true, 'ok')); return; } } A.step('No size works.', A.text('Result', false, 'bad'));
}
A.scenario('Possible', '[5,3,1,2,4]', () => run([5, 3, 1, 2, 4]));
A.scenario('Not possible', '[6,1,2,4]', () => run([6, 1, 2, 4]));
""",
        ),
    ],
)
