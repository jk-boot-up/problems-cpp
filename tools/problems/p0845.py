"""845. Longest Mountain in Array"""

PROBLEM = dict(
    num=845,
    slug='longest-mountain-in-array',
    title='Longest Mountain in Array',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
A mountain has at least 3 elements, rises strictly to a peak and then falls strictly. Return the length of the longest contiguous mountain in `arr`, or 0.

**Example**
```
[2,1,4,7,3,2,5] → 5   (1,4,7,3,2)
[2,2,2]         → 0
```

**Constraints**
* `1 <= arr.length <= 10^4`
""",
    test=r"""
static LongestMountain solution;

TEST(examples) {
    expectEqual(5, solution.longestMountain({2, 1, 4, 7, 3, 2, 5}));
    expectEqual(0, solution.longestMountain({2, 2, 2}));
    expectEqual(0, solution.longestMountain({1, 2, 3}));
    expectEqual(3, solution.longestMountain({0, 1, 0, 1, 0}));
}
""",
    versions=[
        dict(
            name='Lengths of both slopes',
            idea='Compute for each element how long it rises before and falls after it.',
            approach=r"""
**Two passes.** `up[i]` counts rising steps ending at `i`, `down[i]` falling steps starting there. A peak needs both to be positive; its mountain has `up + down + 1` elements.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
""",
            code=r"""
class LongestMountain {
public:
    int longestMountain(const std::vector<int>& arr) {
        int n = std::ssize(arr), best = 0;
        std::vector<int> up(n);
        std::vector<int> down(n);
        for (int i = 1; i < n; ++i)
            if (arr[i - 1] < arr[i]) up[i] = up[i - 1] + 1;
        for (int i = n - 2; i >= 0; --i)
            if (arr[i] > arr[i + 1]) down[i] = down[i + 1] + 1;
        for (int i = 0; i < n; ++i)
            if (up[i] > 0 && down[i] > 0) best = std::max(best, up[i] + down[i] + 1);
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, u = a.map(() => 0), d = a.map(() => 0); A.step('Measure the slopes on both sides of every element.', A.arr('arr', a)); for (let i = 1; i < n; i++) if (a[i - 1] < a[i]) u[i] = u[i - 1] + 1; A.step('Rising steps that end here.', A.arr('arr', a), A.arr('up', u)); for (let i = n - 2; i >= 0; i--) if (a[i] > a[i + 1]) d[i] = d[i + 1] + 1; A.step('Falling steps that start here.', A.arr('arr', a), A.arr('up', u), A.arr('down', d)); let b = 0; a.forEach((x, i) => { if (u[i] && d[i]) { b = Math.max(b, u[i] + d[i] + 1); A.step(`Peak ${x}: ${u[i]} + ${d[i]} + 1 = ${u[i] + d[i] + 1}.`, A.arr('arr', a, { range: [i - u[i], i + d[i]], hl: { [i]: 'ok' } }), A.vars({ best: b })); } }); A.step(`Longest mountain: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two mountains and a plateau', '9 numbers', () => run([1, 3, 2, 2, 4, 6, 5, 3, 0]));
""",
        ),
        dict(
            name='Climb and descend',
            idea='From the foot of a slope go up, then down; the next mountain cannot start before this one ends.',
            approach=r"""
**One walk.** Starting at `foot`, go up while the values rise, then down while they fall. If there were steps in both directions, it is a mountain. Continue at its end, because a new rise can only begin there. If nothing moved, step one ahead.

* Time: **O(n)** — every element is passed a constant number of times.
* Space: **O(1)**
""",
            code=r"""
class LongestMountain {
public:
    int longestMountain(const std::vector<int>& arr) {
        int best = 0, foot = 0;
        while (foot + 1 < std::ssize(arr)) {
            int peak = foot;
            while (peak + 1 < std::ssize(arr) && arr[peak] < arr[peak + 1]) ++peak;
            int end = peak;
            while (end + 1 < std::ssize(arr) && arr[end] > arr[end + 1]) ++end;
            if (peak > foot && end > peak) best = std::max(best, end - foot + 1);
            foot = std::max(end, foot + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let b = 0, f = 0; A.step('Climb up, then go down.', A.arr('arr', a)); while (f + 1 < a.length) { let p = f; while (a[p] < a[p + 1]) p++; let e = p; while (a[e] > a[e + 1]) e++; const ok = p > f && e > p; if (ok) b = Math.max(b, e - f + 1); A.step(ok ? `From ${f} up to the peak at ${p}, down to ${e}: length ${e - f + 1}.` : p > f ? `From ${f} it only rises to ${p}.` : e > p ? `From ${f} it only falls to ${e}.` : `Flat at ${f}: move on.`, A.arr('arr', a, { range: [f, e], hl: { [p]: ok ? 'ok' : 'cur' } }), A.vars({ best: b })); f = Math.max(e, f + 1); } A.step(`Longest mountain: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One mountain', '[2,1,4,7,3,2,5]', () => run([2, 1, 4, 7, 3, 2, 5]));
A.scenario('Two mountains and a plateau', '9 numbers', () => run([1, 3, 2, 2, 4, 6, 5, 3, 0]));
""",
        ),
    ],
)
