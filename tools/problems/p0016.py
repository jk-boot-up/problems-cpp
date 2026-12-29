"""16. 3Sum Closest"""

PROBLEM = dict(
    num=16,
    slug='3sum-closest',
    title='3Sum Closest',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Find three numbers in `nums` whose sum is closest to `target` and return that sum. Exactly one answer exists.

**Example**
```
nums = [-1,2,1,-4], target = 1 → 2   (-1 + 2 + 1)
nums = [0,0,0], target = 1     → 0
```

**Constraints**
* `3 <= nums.length <= 500`
""",
    test=r"""
static ThreeSumClosest solution;

TEST(examples) {
    expectEqual(2, solution.threeSumClosest({-1, 2, 1, -4}, 1));
    expectEqual(0, solution.threeSumClosest({0, 0, 0}, 1));
    expectEqual(3, solution.threeSumClosest({1, 1, 1, 0}, 100));
}
""",
    versions=[
        dict(
            name='Test all triples',
            idea='Compute every sum of three numbers and keep the closest one.',
            approach=r"""
**Brute force.** No order is needed, and an exact hit cannot be improved.

* Time: **O(n³)** — all groups of three.
* Space: **O(1)**
""",
            code=r"""
class ThreeSumClosest {
public:
    int threeSumClosest(const std::vector<int>& nums, int target) {
        int n = std::ssize(nums), best = nums[0] + nums[1] + nums[2];
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                for (int k = j + 1; k < n; ++k) {
                    int sum = nums[i] + nums[j] + nums[k];
                    if (std::abs(sum - target) < std::abs(best - target)) best = sum;
                }
            }
        }
        return best;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(a, t) {
  let b = null; A.step(`Which sum is closest to ${t}?`, A.arr('nums', a)); const n = a.length; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) { const s = a[i] + a[j] + a[k], d = Math.abs(s - t), o = b === null || d < Math.abs(b - t); if (o) b = s; A.step(`${a[i]} + ${a[j]} + ${a[k]} = ${s}, distance ${d}${o ? ', the closest so far' : ''}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad', [j]: o ? 'ok' : 'bad', [k]: o ? 'ok' : 'bad' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[-1,2,1,-4], target 1', () => run([-1, 2, 1, -4], 1));
A.scenario('Five numbers', '[4,0,5,-5,3], target 6', () => run([4, 0, 5, -5, 3], 6));
""",
        ),
        dict(
            name='Sort + two pointers',
            idea='Sort, fix one number, and move two pointers toward the target sum, remembering the closest sum seen.',
            approach=r"""
**Two pointers per fixed element.** Sort. For each `i`, move `l` and `r` inward: if the sum is below the target, `l++`; above, `r--`;
equal, return immediately. Track the sum with the smallest distance.

* Time: **O(n²)** — n fixed values × a linear scan.
* Space: **O(log n)** — sorting.
""",
            code=r"""
class ThreeSumClosest {
public:
    int threeSumClosest(const std::vector<int>& nums, int target) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int best = a[0] + a[1] + a[2];
        for (int i = 0; i < std::ssize(a) - 2; ++i) {
            int l = i + 1, r = std::ssize(a) - 1;
            while (l < r) {
                int sum = a[i] + a[l] + a[r];
                if (std::abs(sum - target) < std::abs(best - target)) best = sum;
                if (sum < target) ++l;
                else if (sum > target) --r;
                else return sum;
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(nums, t) {
  const a = nums.slice().sort((x, y) => x - y); let best = a[0] + a[1] + a[2];
  A.step(`Sort, then for each fixed number move two pointers toward ${t}.`, A.arr('sorted', a), A.vars({ target: t, best }));
  for (let i = 0; i < a.length - 2; i++) {
    let l = i + 1, r = a.length - 1;
    while (l < r) {
      const s = a[i] + a[l] + a[r];
      if (Math.abs(s - t) < Math.abs(best - t)) best = s;
      A.step(`${a[i]} + ${a[l]} + ${a[r]} = ${s}${s === best ? ' (closest so far)' : ''}. ${s < t ? 'Too small: move l right.' : s > t ? 'Too big: move r left.' : 'Exactly the target.'}`, A.arr('sorted', a, { ptr: [[i, 'i'], [l, 'l'], [r, 'r']], hl: { [i]: 'alt', [l]: 'cur', [r]: 'cur' } }), A.vars({ target: t, best }));
      if (s === t) { A.step('Exact match.', A.text('Result', s, 'ok')); return; }
      if (s < t) l++; else r--;
    }
  }
  A.step(`Closest sum: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [-1,2,1,-4], target = 1', () => run([-1, 2, 1, -4], 1));
""",
        ),
    ],
)
