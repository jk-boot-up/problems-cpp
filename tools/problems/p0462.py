"""462. Minimum Moves to Equal Array Elements II"""

PROBLEM = dict(
    num=462,
    slug='minimum-moves-to-equal-array-elements-ii',
    title='Minimum Moves to Equal Array Elements II',
    diff='Medium',
    topic='Sorting',
    spec=r"""
One move adds or subtracts 1 from an element. Return the fewest moves that make all elements equal.

**Example**
```
[1,2,3]    → 2
[1,10,2,9] → 16
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`
""",
    test=r"""
static EqualElementsBySteps solution;

TEST(examples) {
    expectEqual(2, solution.minMoves2({1, 2, 3}));
    expectEqual(16, solution.minMoves2({1, 10, 2, 9}));
    expectEqual(0, solution.minMoves2({5}));
    expectEqual(14, solution.minMoves2({1, 0, 0, 8, 6}));
}
""",
    versions=[
        dict(
            name='Sort and pair the ends',
            idea='In sorted order, the smallest and the largest number have to meet somewhere between them.',
            approach=r"""
**No median needed.** Bringing the outer pair together costs their difference, wherever they meet in between. The same holds for the next pair, and all can meet in the middle.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class EqualElementsBySteps {
public:
    int minMoves2(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int moves = 0;
        for (int l = 0, r = std::ssize(nums) - 1; l < r; ++l, --r) moves += nums[r] - nums[l];
        return moves;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); let s = 0; A.step('Sort the numbers.', A.arr('nums', a)); for (let l = 0, r = a.length - 1; l < r; l++, r--) { s += a[r] - a[l]; A.step(`${a[l]} and ${a[r]} meet after ${a[r] - a[l]} moves in total.`, A.arr('nums', a, { hl: { [l]: 'cur', [r]: 'cur' } }), A.vars({ moves: s })); } A.step('All pairs can meet at the median.', A.arr('nums', a, { hl: { [a.length >> 1]: 'ok' } })); A.step(`${s} moves.`, A.text('Result', s, 'ok'));
}
A.scenario('Five numbers', '[1,0,0,8,6]', () => run([1, 0, 0, 8, 6]));
""",
        ),
        dict(
            name='Quickselect the median',
            idea='The best common value is the median, which can be found without sorting everything.',
            approach=r"""
**Why the median.** Moving the target by 1 changes the distance to every number by 1. As long as more numbers lie on one side, it pays to move there. Quickselect partitions the array around a pivot (into smaller, equal, larger) and continues only on the side with the middle position.

* Time: **O(n)** — expected, with a random pivot.
* Space: **O(1)** — in place.
""",
            code=r"""
class EqualElementsBySteps {
public:
    int minMoves2(std::vector<int> nums) {
        int middle = std::ssize(nums) / 2, lo = 0, hi = std::ssize(nums) - 1;
        std::mt19937 random(std::random_device{}());
        while (lo < hi) {
            int pivot = nums[lo + std::uniform_int_distribution<int>(0, hi - lo)(random)], less = lo, more = hi;
            for (int i = lo; i <= more;) {
                if (nums[i] < pivot) swap(nums, i++, less++);
                else if (nums[i] > pivot) swap(nums, i, more--);
                else ++i;
            }
            if (middle < less) hi = less - 1;
            else if (middle > more) lo = more + 1;
            else break;
        }
        int median = nums[middle];
        long long moves = 0;
        for (int x : nums) moves += std::abs(static_cast<long long>(x) - median);
        return static_cast<int>(moves);
    }

private:
    void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            trace=r"""
function run(a) {
  a = a.slice(); const m = a.length >> 1; let l = 0, h = a.length - 1; A.step(`The element at index ${m} of the sorted order is wanted.`, A.arr('nums', a, { hl: { [m]: 'alt' } })); while (l < h) { const p = a[(l + h) >> 1], x = a.slice(l, h + 1), s = x.filter(y => y < p), e = x.filter(y => y === p), g = x.filter(y => y > p); a.splice(l, x.length, ...s, ...e, ...g); const u = l + s.length, v = u + e.length - 1; A.step(`Pivot ${p}: smaller numbers to the left, larger ones to the right.`, A.arr('nums', a, { range: [l, h], hl: Object.fromEntries(e.map((_, i) => [u + i, 'ok'])) })); if (m < u) h = u - 1; else if (m > v) l = v + 1; else break; A.step(`Index ${m} is in the ${m < u ? 'left' : 'right'} part: go on there.`, A.arr('nums', a, { range: [l, h], hl: { [m]: 'alt' } })); } const t = a[m], d = a.map(x => Math.abs(x - t)); A.step(`The median is ${t}.`, A.arr('nums', a, { hl: { [m]: 'ok' } }), A.arr('distance', d)); const r = d.reduce((x, y) => x + y); A.step(`${d.join(' + ')} = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five numbers', '[1,0,0,8,6]', () => run([1, 0, 0, 8, 6]));
A.scenario('Even number of elements', '[1,10,2,9]', () => run([1, 10, 2, 9]));
""",
        ),
    ],
)
