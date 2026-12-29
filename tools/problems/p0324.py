"""324. Wiggle Sort II"""

PROBLEM = dict(
    num=324,
    slug='wiggle-sort-ii',
    title='Wiggle Sort II',
    diff='Medium',
    topic='Sorting',
    spec=r"""
Reorder `nums` in place so that `nums[0] < nums[1] > nums[2] < nums[3] …`. A solution always exists.

**Example**
```
[1,5,1,1,6,4] → [1,6,1,5,1,4]
[1,3,2,2,3,1] → [2,3,1,3,1,2]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, `0 <= nums[i] <= 5000`
""",
    test=r"""
static WiggleSortTwo solution;

static void check(const std::vector<int>& nums) {
    std::vector<int> a = nums;
    std::vector<int> b = nums;
    solution.wiggleSort(a);
    for (int i = 1; i < std::ssize(a); ++i) expectTrue(i % 2 == 1 ? a[i - 1] < a[i] : a[i - 1] > a[i]);
    std::sort(a.begin(), a.end());
    std::sort(b.begin(), b.end());
    expectEqual(b, a);
}

TEST(examples) {
    check({1, 5, 1, 1, 6, 4});
    check({1, 3, 2, 2, 3, 1});
    check({4, 5, 5, 6});
    check({1});
    check({1, 1, 2, 1, 2, 2, 1});
}
""",
    versions=[
        dict(
            name='Sort and mix two halves',
            idea='Sort a copy and take from the ends of the lower and the upper half in turn.',
            approach=r"""
**Backwards from both halves.** The even places get the lower half, the odd places the upper half, each from its largest value down. Going backwards keeps equal values around the median apart.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
""",
            code=r"""
class WiggleSortTwo {
public:
    void wiggleSort(std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int low = (std::ssize(nums) - 1) / 2, high = std::ssize(nums) - 1;
        for (int i = 0; i < std::ssize(nums); ++i) nums[i] = i % 2 == 0 ? sorted[low--] : sorted[high--];
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), n = a.length, o = []; let l = (n - 1) >> 1, h = n - 1; const m = l; A.step('Sort a copy and divide it into a lower and an upper half.', A.arr('sorted', s, { hl: Object.fromEntries(s.map((_, i) => [i, i <= m ? 'sel' : 'alt'])) })); for (let i = 0; i < n; i++) { const p = i % 2 ? h-- : l--; o.push(s[p]); A.step(`Place ${i}: take ${s[p]} from the ${i % 2 ? 'upper' : 'lower'} half.`, A.arr('sorted', s, { hl: { ...Object.fromEntries(s.map((_, j) => [j, j <= m ? 'sel' : 'alt'])), [p]: 'cur' } }), A.arr('result', o, { hl: { [i]: 'ok' } })); } A.step('Done.', A.arr('Result', o));
}
A.scenario('Three equal values', '[1,5,1,1,6,4]', () => run([1, 5, 1, 1, 6, 4]));
""",
        ),
        dict(
            name='Fill from the largest with counters',
            idea='Write the values in falling order to the odd places first, then to the even ones.',
            approach=r"""
**Keep equal values apart.** In falling order, the larger half goes to the odd places 1, 3, 5 …, the smaller half to 0, 2, 4 …. Copies of the median end up at the last odd and the first even places, which are never neighbours for a solvable input. Since values are at most 5000, counters give the falling order without sorting.

* Time: **O(n + V)** — `V` is the largest value, 5000.
* Space: **O(V)** — the counters.
""",
            code=r"""
class WiggleSortTwo {
public:
    void wiggleSort(std::vector<int>& nums) {
        std::vector<int> count(5001);
        for (int x : nums) ++count[x];
        int value = 5000;
        for (int start = 1; start >= 0; --start) {
            for (int i = start; i < std::ssize(nums); i += 2) {
                while (count[value] == 0) --value;
                nums[i] = value;
                --count[value];
            }
        }
    }
};
""",
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => y - x), o = a.map(() => ''); let k = 0; A.step('Take the values from the largest to the smallest.', A.arr('nums', a), A.arr('falling order', s)); for (const st of [1, 0]) for (let i = st; i < a.length; i += 2) { o[i] = s[k]; A.step(`${s[k]} goes to ${st ? 'odd' : 'even'} place ${i}.`, A.arr('falling order', s, { hl: { [k]: 'cur' } }), A.arr('result', o, { hl: { [i]: 'ok' } })); k++; } A.step('The values go up and down in turn.', A.arr('Result', o, { hl: Object.fromEntries(o.map((_, i) => [i, i % 2 ? 'ok' : 'sel'])) }));
}
A.scenario('Three equal values', '[1,5,1,1,6,4]', () => run([1, 5, 1, 1, 6, 4]));
A.scenario('Pairs of equal values', '[1,3,2,2,3,1]', () => run([1, 3, 2, 2, 3, 1]));
""",
        ),
    ],
)
