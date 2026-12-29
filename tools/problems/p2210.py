"""2210. Count Hills and Valleys in an Array"""

PROBLEM = dict(
    num=2210,
    slug='count-hills-and-valleys-in-an-array',
    title='Count Hills and Valleys in an Array',
    diff='Easy',
    topic='Array',
    spec=r"""
Equal neighbours form one group. A group is a hill if the closest different values on both sides are smaller, and a valley if both are larger. Groups at the border do not count. Return the number of hills and valleys.

**Example**
```
[2,4,1,1,6,5] → 3
[6,6,5,5,4,1] → 0
```

**Constraints**
* `3 <= n <= 100`
""",
    test=r"""
static HillsAndValleys solution;

TEST(examples) {
    expectEqual(3, solution.countHillValley({2, 4, 1, 1, 6, 5}));
    expectEqual(0, solution.countHillValley({6, 6, 5, 5, 4, 1}));
    expectEqual(0, solution.countHillValley({1, 1, 1}));
}
""",
    versions=[
        dict(
            name='Search both neighbours',
            idea='For the first element of each group, go left and right to the next different value.',
            approach=r"""
**Definition as code.** Equal values are skipped on both sides with loops. Only the first element of a group counts.

* Time: **O(n²)** — both searches can go through the whole array.
* Space: **O(1)**
""",
            code=r"""
class HillsAndValleys {
public:
    int countHillValley(const std::vector<int>& nums) {
        int count = 0;
        for (int i = 1; i < std::ssize(nums); ++i) {
            if (nums[i] == nums[i - 1]) continue;
            int right = i;
            while (right < std::ssize(nums) && nums[right] == nums[i]) ++right;
            if (right == std::ssize(nums)) break;
            if ((nums[i - 1] < nums[i]) == (nums[right] < nums[i])) ++count;
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let c = 0; A.step('Find the next different value on both sides.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) { if (a[i] === a[i - 1]) { A.step(`Index ${i} belongs to the group before it.`, A.arr('nums', a, { hl: { [i]: 'sel' } }), A.vars({ count: c })); continue; } let r = i; while (r < a.length && a[r] === a[i]) r++; if (r === a.length) { A.step(`${a[i]} has no different value on the right.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.vars({ count: c })); break; } const h = a[i - 1] < a[i] && a[r] < a[i], v = a[i - 1] > a[i] && a[r] > a[i]; if (h || v) c++; A.step(`${a[i]} between ${a[i - 1]} and ${a[r]}: ${h ? 'a hill' : v ? 'a valley' : 'neither'}.`, A.arr('nums', a, { hl: { [i - 1]: 'cur', [r]: 'cur', [i]: h || v ? 'ok' : 'bad' } }), A.vars({ count: c })); } A.step(`${c} hills and valleys.`, A.text('Result', c, c ? 'ok' : 'bad'));
}
A.scenario('Hills and a valley', '[2,4,1,1,6,5]', () => run([2, 4, 1, 1, 6, 5]));
""",
        ),
        dict(
            name='Remember the last different value',
            idea='Skip equal neighbours and keep the last value that was different.',
            approach=r"""
**Test at the end of a group.** At index `i` with `nums[i] != nums[i + 1]`, a group ends. Its right neighbour is `nums[i + 1]`, its left neighbour is the last different value `left`. Both must be on the same side. Afterwards, this group becomes the new left neighbour.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class HillsAndValleys {
public:
    int countHillValley(const std::vector<int>& nums) {
        int count = 0, left = nums[0];
        for (int i = 1; i < std::ssize(nums) - 1; ++i) {
            int x = nums[i], right = nums[i + 1];
            if (x == right) continue;
            if ((left < x && right < x) || (left > x && right > x)) ++count;
            left = x;
        }
        return count;
    }
};
""",
            trace=r"""
function run(a) {
  let c = 0, l = a[0]; A.step('Look at each group of equal values once.', A.arr('nums', a), A.vars({ left: l })); for (let i = 1; i < a.length - 1; i++) { const x = a[i], r = a[i + 1]; if (x === r) { A.step(`${x} is followed by the same value: wait for the end of the group.`, A.arr('nums', a, { hl: { [i]: 'sel', [i + 1]: 'sel' } }), A.vars({ left: l, count: c })); continue; } const h = l < x && r < x, v = l > x && r > x; if (h || v) c++; A.step(`${l}, ${x}, ${r}: ${h ? 'a hill' : v ? 'a valley' : 'neither'}.`, A.arr('nums', a, { hl: { [i]: h ? 'ok' : v ? 'alt' : 'bad', [i + 1]: 'cur' } }), A.vars({ left: l, count: c })); l = x; } A.step(`${c} hills and valleys.`, A.text('Result', c, c ? 'ok' : 'bad'));
}
A.scenario('Hills and a valley', '[2,4,1,1,6,5]', () => run([2, 4, 1, 1, 6, 5]));
A.scenario('Only downwards', '[6,6,5,5,4,1]', () => run([6, 6, 5, 5, 4, 1]));
""",
        ),
    ],
)
