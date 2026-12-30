"""611. Valid Triangle Number"""

PROBLEM = dict(
    num=611,
    slug='valid-triangle-number',
    title='Valid Triangle Number',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Return the number of index triplets of `nums` whose values can be the sides of a triangle.

**Example**
```
[2,2,3,4] → 3
[4,2,3,4] → 4
```

**Constraints**
* `1 <= nums.length <= 1000`, `0 <= nums[i] <= 1000`
""",
    test=r"""
static ValidTriangleNumber solution;

TEST(examples) {
    expectEqual(3, solution.triangleNumber({2, 2, 3, 4}));
    expectEqual(4, solution.triangleNumber({4, 2, 3, 4}));
    expectEqual(0, solution.triangleNumber({0, 0, 0}));
    expectEqual(0, solution.triangleNumber({1, 2, 3}));
}
""",
    versions=[
        dict(
            name='Test all triplets',
            idea='Try every three sides after sorting.',
            approach=r"""
**Brute force.** Three nested loops with the condition `a + b > c`.

* Time: **O(n³)** — all triplets.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class ValidTriangleNumber {
public:
    int triangleNumber(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                for (int k = j + 1; k < std::ssize(nums); ++k)
                    if (nums[i] + nums[j] > nums[k]) ++total;
        return total;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); let t = 0; A.step('Sort, then test every triplet.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) for (let k = j + 1; k < a.length; k++) { const ok = a[i] + a[j] > a[k]; if (ok) t++; A.step(`${a[i]} + ${a[j]} ${ok ? '>' : '≤'} ${a[k]}.`, A.arr('nums', a, { hl: { [i]: ok ? 'ok' : 'bad', [j]: ok ? 'ok' : 'bad', [k]: 'alt' } }), A.vars({ total: t })); } A.step(`${t} triangles.`, A.text('Result', t, 'ok'));
}
A.scenario('Four sides', '[2,2,3,4]', () => run([2, 2, 3, 4]));
""",
        ),
        dict(
            name='Binary search for the third side',
            idea='For every two shorter sides, search how far the third side may go.',
            approach=r"""
**Sorted lookup.** For `i < j`, the third side must be smaller than `nums[i] + nums[j]`. Binary search finds the first index that is too large; everything between `j` and it works.

* Time: **O(n² log n)** — a search for each pair.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class ValidTriangleNumber {
public:
    int triangleNumber(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                int lo = j + 1, hi = std::ssize(nums);
                while (lo < hi) {
                    int mid = std::midpoint(lo, hi);
                    if (nums[mid] < nums[i] + nums[j]) lo = mid + 1;
                    else hi = mid;
                }
                total += lo - j - 1;
            }
        }
        return total;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); let t = 0; A.step('Sort the sides.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length - 1; j++) { let k = j + 1; while (k < a.length && a[k] < a[i] + a[j]) k++; t += k - j - 1; A.step(`${a[i]} and ${a[j]}: the third side must be below ${a[i] + a[j]}: ${k - j - 1} choice${k - j === 2 ? '' : 's'}.`, A.arr('nums', a, { hl: { [i]: 'cur', [j]: 'cur', ...Object.fromEntries(a.map((_, q) => [q, q]).filter(([q]) => q > j).map(([q]) => [q, q < k ? 'ok' : 'bad'])) } }), A.vars({ total: t })); } A.step(`${t} triangles.`, A.text('Result', t, 'ok'));
}
A.scenario('Five sides', '[1,3,4,5,6]', () => run([1, 3, 4, 5, 6]));
""",
        ),
        dict(
            name='Fix the longest side',
            idea='With the longest side fixed, two pointers find all pairs whose sum is larger.',
            approach=r"""
**One condition is enough.** After sorting, `a <= b <= c` form a triangle exactly if `a + b > c`. For each `c`, start with the smallest `a` and the largest `b`. If their sum is larger, every `a` up to `b` works with this `b`: add `hi - lo` and lower `b`. Otherwise raise `a`.

* Time: **O(n²)** — one two-pointer pass per longest side.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class ValidTriangleNumber {
public:
    int triangleNumber(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int total = 0;
        for (int c = std::ssize(nums) - 1; c >= 2; --c) {
            for (int lo = 0, hi = c - 1; lo < hi;) {
                if (nums[lo] + nums[hi] > nums[c]) total += hi-- - lo;
                else ++lo;
            }
        }
        return total;
    }
};
""",
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); let t = 0; A.step('Sort the sides.', A.arr('nums', a)); for (let c = a.length - 1; c >= 2; c--) for (let l = 0, h = c - 1; l < h;) { const ok = a[l] + a[h] > a[c]; if (ok) t += h - l; A.step(ok ? `${a[l]} + ${a[h]} > ${a[c]}: every partner from ${l} to ${h - 1} works, add ${h - l}.` : `${a[l]} + ${a[h]} ≤ ${a[c]}: a longer short side is needed.`, A.arr('nums', a, { hl: { [l]: 'cur', [h]: ok ? 'ok' : 'cur', [c]: 'alt' } }), A.vars({ total: t })); if (ok) h--; else l++; } A.step(`${t} triangles.`, A.text('Result', t, 'ok'));
}
A.scenario('Four sides', '[2,2,3,4]', () => run([2, 2, 3, 4]));
A.scenario('Five sides', '[1,3,4,5,6]', () => run([1, 3, 4, 5, 6]));
""",
        ),
    ],
)
