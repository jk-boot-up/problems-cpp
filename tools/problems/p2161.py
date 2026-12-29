"""2161. Partition Array According to Given Pivot"""

PROBLEM = dict(
    num=2161,
    slug='partition-array-according-to-given-pivot',
    title='Partition Array According to Given Pivot',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Rearrange `nums`: first all numbers below `pivot`, then those equal to it, then the larger ones. Smaller and larger numbers keep their relative order.

**Example**
```
[9,12,5,10,14,3,10], pivot = 10 → [9,5,3,10,10,12,14]
[-3,4,3,2], pivot = 2           → [-3,2,4,3]
```

**Constraints**
* up to `10^5` numbers
""",
    test=r"""
static PivotPartition solution;

TEST(examples) {
    expectEqual({9, 5, 3, 10, 10, 12, 14}, solution.pivotArray({9, 12, 5, 10, 14, 3, 10}, 10));
    expectEqual({-3, 2, 4, 3}, solution.pivotArray({-3, 4, 3, 2}, 2));
    expectEqual({7}, solution.pivotArray({7}, 7));
}
""",
    versions=[
        dict(
            name='Three passes',
            idea='Copy the smaller, then the equal, then the larger numbers.',
            approach=r"""
**Group by group.** Each pass reads from left to right, so the order is kept automatically.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the result.
""",
            code=r"""
class PivotPartition {
public:
    std::vector<int> pivotArray(const std::vector<int>& nums, int pivot) {
        std::vector<int> out(nums.size());
        int next = 0;
        for (int group = -1; group <= 1; ++group)
            for (int x : nums)
                if (((x > pivot) - (x < pivot)) == group) out[next++] = x;
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, p) {
  const R = a.map(() => ''); let k = 0; A.step(`Pivot ${p}.`, A.arr('nums', a)); [['smaller', x => x < p], ['equal', x => x === p], ['larger', x => x > p]].forEach(([n, f]) => { const h = {}, g = {}; a.forEach((x, i) => { if (f(x)) { h[i] = 'cur'; g[k] = 'ok'; R[k++] = x; } }); A.step(`Copy the ${n} numbers.`, A.arr('nums', a, { hl: h }), A.arr('out', R, { hl: g })); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Pivot occurs twice', 'pivot = 10', () => run([9, 12, 5, 10, 14, 3, 10], 10));
""",
        ),
        dict(
            name='Fill from both ends',
            idea='Two pointers read in opposite directions, so both groups keep their order.',
            approach=r"""
**One loop, two directions.** Reading from the left, write smaller numbers from the front. Reading from the right, write larger numbers from the back. Everything in between is the pivot.

* Time: **O(n)** — one loop.
* Space: **O(n)** — the result; keeping the order in place would be much slower.
""",
            code=r"""
class PivotPartition {
public:
    std::vector<int> pivotArray(const std::vector<int>& nums, int pivot) {
        int n = std::ssize(nums), front = 0, back = n - 1;
        std::vector<int> out(n);
        for (int i = 0, j = n - 1; i < n; ++i, --j) {
            if (nums[i] < pivot) out[front++] = nums[i];
            if (nums[j] > pivot) out[back--] = nums[j];
        }
        while (front <= back) out[front++] = pivot;
        return out;
    }
};
""",
            trace=r"""
function run(a, p) {
  const n = a.length, R = a.map(() => ''); let f = 0, b = n - 1; A.step(`Pivot ${p}: read from both ends.`, A.arr('nums', a), A.arr('out', R)); for (let i = 0, j = n - 1; i < n; i++, j--) { const h = {}, T = []; if (a[i] < p) { h[f] = 'ok'; R[f++] = a[i]; T.push(`${a[i]} is smaller, write it in front`); } if (a[j] > p) { h[b] = 'alt'; R[b--] = a[j]; T.push(`${a[j]} is larger, write it at the back`); } A.step(`${T.length ? T.join('; ') : `Left ${a[i]}, right ${a[j]}: nothing to write`}.`, A.arr('nums', a, { hl: { [j]: 'alt', [i]: 'cur' } }), A.arr('out', R, { hl: h })); } const h = {}; while (f <= b) { h[f] = 'cur'; R[f++] = p; } A.step('Fill the gap with the pivot.', A.arr('out', R, { hl: h })); A.step('Done.', A.arr('Result', R));
}
A.scenario('Pivot occurs twice', 'pivot = 10', () => run([9, 12, 5, 10, 14, 3, 10], 10));
A.scenario('Pivot occurs once', 'pivot = 2', () => run([-3, 4, 3, 2], 2));
""",
        ),
    ],
)
