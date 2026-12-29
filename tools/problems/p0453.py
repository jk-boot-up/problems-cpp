"""453. Minimum Moves to Equal Array Elements"""

PROBLEM = dict(
    num=453,
    slug='minimum-moves-to-equal-array-elements',
    title='Minimum Moves to Equal Array Elements',
    diff='Medium',
    topic='Math',
    spec=r"""
In one move, increase `n - 1` elements of `nums` by 1. Return the minimum number of moves until all elements are equal.

**Example**
```
[1,2,3] → 3
[1,1,1] → 0
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`
""",
    test=r"""
static MinMovesEqual solution;

TEST(examples) {
    expectEqual(3, solution.minMoves({1, 2, 3}));
    expectEqual(0, solution.minMoves({1, 1, 1}));
    expectEqual(5, solution.minMoves({-2, 3}));
    expectEqual(7, solution.minMoves({1, 2, 5, 3}));
}
""",
    versions=[
        dict(
            name='Play the moves',
            idea='Raise everything but the current maximum until all are equal.',
            approach=r"""
**Simulation.** In the best strategy the left-out element is always a largest one. Repeat until minimum and maximum agree.

* Time: **O(n · M)** — `M` moves, up to n · (max − min).
* Space: **O(1)**
""",
            code=r"""
class MinMovesEqual {
public:
    int minMoves(std::vector<int> nums) {
        for (int moves = 0;; ++moves) {
            int max = 0;
            bool equal = true;
            for (int i = 1; i < std::ssize(nums); ++i) {
                equal &= nums[i] == nums[0];
                if (nums[i] > nums[max]) max = i;
            }
            if (equal) return moves;
            for (int i = 0; i < std::ssize(nums); ++i)
                if (i != max) ++nums[i];
        }
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice(); A.step('Leave out a largest element in every move.', A.arr('nums', a)); let n = 0; while (Math.min(...a) !== Math.max(...a)) { const m = a.indexOf(Math.max(...a)); a = a.map((x, i) => (i === m ? x : x + 1)); n++; A.step(`Move ${n}: raise all but index ${m}.`, A.arr('nums', a, { hl: { [m]: 'bad' } }), A.vars({ moves: n })); } A.step(`All equal after ${n} moves.`, A.text('Result', n, 'ok'));
}
A.scenario('Three numbers', '[1,2,3]', () => run([1, 2, 3]));
""",
        ),
        dict(
            name='Sort and add differences',
            idea='After sorting, count how far each element is above the smallest.',
            approach=r"""
**Difference to the first.** Sort; the first element is the minimum. Add the distance of every other element to it.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MinMovesEqual {
public:
    int minMoves(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int moves = 0;
        for (int i = std::ssize(nums) - 1; i > 0; --i) moves += nums[i] - nums[0];
        return moves;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Unsorted.', A.arr('nums', a)); a = a.slice().sort((x, y) => x - y); let t = 0; A.step('Sort: the first element is the smallest.', A.arr('nums', a, { hl: { 0: 'ok' } })); for (let i = a.length - 1; i; i--) { t += a[i] - a[0]; A.step(`${a[i]} − ${a[0]} = ${a[i] - a[0]}.`, A.arr('nums', a, { hl: { 0: 'ok', [i]: 'cur' } }), A.vars({ moves: t })); } A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Four numbers', '[1,2,5,3]', () => run([1, 2, 5, 3]));
""",
        ),
        dict(
            name='Lower one instead of raising the rest',
            idea='Raising all but one by 1 looks, relatively, the same as lowering that one by 1.',
            approach=r"""
**Only differences matter.** The move changes the differences exactly as if the left-out element were decreased by 1. Then everything must come down to the minimum, which takes `sum - n · min` moves.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MinMovesEqual {
public:
    int minMoves(const std::vector<int>& nums) {
        long long sum = 0;
        int min = INT_MAX;
        for (int x : nums) {
            sum += x;
            min = std::min(min, x);
        }
        return static_cast<int>(sum - static_cast<long long>(min) * std::ssize(nums));
    }
};
""",
            trace=r"""
function run(a) {
  const m = Math.min(...a); let t = 0; A.step('Raising all others by 1 changes the differences like lowering one element by 1.', A.arr('nums', a)); A.step(`So bring everything down to the minimum, ${m}.`, A.arr('nums', a, { hl: { [a.indexOf(m)]: 'ok' } }));
  a.forEach((x, i) => { t += x - m; A.step(`${x} needs ${x - m}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ moves: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three numbers', '[1,2,3]', () => run([1, 2, 3]));
A.scenario('Four numbers', '[1,2,5,3]', () => run([1, 2, 5, 3]));
""",
        ),
    ],
)
