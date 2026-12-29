"""1526. Minimum Number of Increments on Subarrays to Form a Target Array"""

PROBLEM = dict(
    num=1526,
    slug='minimum-number-of-increments-on-subarrays-to-form-a-target-array',
    title='Minimum Number of Increments on Subarrays to Form a Target Array',
    diff='Hard',
    topic='Greedy',
    spec=r"""
Starting from zeros, one operation adds 1 to every element of a chosen subarray. Return the fewest operations that produce `target`.

**Example**
```
[1,2,3,2,1] → 3
[3,1,1,2]   → 4
[3,1,5,4,2] → 7
```

**Constraints**
* `1 <= target.length <= 10^5`, values up to `10^5`
""",
    test=r"""
static MinIncrementsOnSubarrays solution;

TEST(examples) {
    expectEqual(3, solution.minNumberOperations({1, 2, 3, 2, 1}));
    expectEqual(4, solution.minNumberOperations({3, 1, 1, 2}));
    expectEqual(7, solution.minNumberOperations({3, 1, 5, 4, 2}));
    expectEqual(1, solution.minNumberOperations({1, 1, 1, 1}));
}
""",
    versions=[
        dict(
            name='Divide at the minimum',
            idea='Raise the whole range to its smallest value, then solve the parts between the minima.',
            approach=r"""
**Recursion.** A range needs `min - base` operations as a whole. The minimum splits it into two parts that start from this level. For sorted input, each split removes one element only.

* Time: **O(n²)** — a scan per split in the worst case.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class MinIncrementsOnSubarrays {
public:
    int minNumberOperations(const std::vector<int>& target) {
        return solve(target, 0, static_cast<int>(target.size()), 0);
    }

private:
    int solve(const std::vector<int>& a, int from, int to, int base) {
        if (from >= to) return 0;
        int low = from;
        for (int i = from; i < to; ++i)
            if (a[i] < a[low]) low = i;
        return a[low] - base + solve(a, from, low, a[low]) + solve(a, low + 1, to, a[low]);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  let s = 0; const cur = a.map(() => 0); A.step('Raise each range to its minimum.', A.arr('target', a), A.arr('current', cur)); (function f(l, r, b) { if (l >= r) return; let m = l; for (let i = l; i < r; i++) if (a[i] < a[m]) m = i; const d = a[m] - b; s += d; for (let i = l; i < r; i++) cur[i] = a[m]; A.step(`Range ${l} to ${r - 1}: minimum ${a[m]}, ${d} operation${d === 1 ? '' : 's'}.`, A.arr('target', a, { range: [l, r - 1], hl: { [m]: 'ok' } }), A.arr('current', cur, { range: [l, r - 1] }), A.vars({ operations: s })); f(l, m, a[m]); f(m + 1, r, a[m]); })(0, a.length, 0); A.step(`${s} operations.`, A.text('Result', s, 'ok'));
}
A.scenario('Two hills', '[3,1,5,4,2]', () => run([3, 1, 5, 4, 2]));
""",
        ),
        dict(
            name='Sum of all rises',
            idea='Operations continue from one element to the next; only a rise needs new ones.',
            approach=r"""
**Count the starts.** At element `i`, `target[i]` operations are active. All that were active at `i - 1` can go on for free. If the target is higher, exactly the difference must start here; if lower, some just end.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MinIncrementsOnSubarrays {
public:
    int minNumberOperations(const std::vector<int>& target) {
        int operations = target[0];
        for (int i = 1; i < std::ssize(target); ++i) operations += std::max(0, target[i] - target[i - 1]);
        return operations;
    }
};
""",
            trace=r"""
function run(a) {
  const H = Math.max(...a), G = [...Array(H).keys()].map(r => a.map(x => (x >= H - r ? '■' : ''))); let s = 0; A.step('Draw the target as columns. Each horizontal bar is one operation.', A.grid('target', G), A.arr('target', a)); a.forEach((x, i) => { const p = i ? a[i - 1] : 0, d = Math.max(0, x - p); s += d; const hl = {}; for (let h = p + 1; h <= x; h++) hl[`${H - h},${i}`] = 'ok'; A.step(d ? `From ${p} to ${x}: ${d} new bar${d > 1 ? 's' : ''} start${d > 1 ? '' : 's'}.` : `From ${p} to ${x}: nothing new.`, A.grid('target', G, { hl }), A.vars({ operations: s })); }); A.step(`${s} operations.`, A.text('Result', s, 'ok'));
}
A.scenario('One hill', '[1,2,3,2,1]', () => run([1, 2, 3, 2, 1]));
A.scenario('Two hills', '[3,1,5,4,2]', () => run([3, 1, 5, 4, 2]));
""",
        ),
    ],
)
