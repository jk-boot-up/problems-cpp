"""3010. Divide an Array Into Subarrays With Minimum Cost I"""

PROBLEM = dict(
    num=3010,
    slug='divide-an-array-into-subarrays-with-minimum-cost-i',
    title='Divide an Array Into Subarrays With Minimum Cost I',
    diff='Easy',
    topic='Array',
    spec=r"""
Divide `nums` into three consecutive non-empty parts. The cost of a part is its first element. Return the smallest total cost.

**Example**
```
[1,2,3,12] → 6
[5,4,3]    → 12
[10,3,1,1] → 12
```

**Constraints**
* `3 <= n <= 50`, `1 <= nums[i] <= 50`
""",
    test=r"""
static ThreePartsMinimumCost solution;

TEST(examples) {
    expectEqual(6, solution.minimumCost({1, 2, 3, 12}));
    expectEqual(12, solution.minimumCost({5, 4, 3}));
    expectEqual(12, solution.minimumCost({10, 3, 1, 1}));
}
""",
    versions=[
        dict(
            name='Try all divisions',
            idea='Choose the start of the second and third part with two loops.',
            approach=r"""
**Brute force.** Fast enough for 50 elements.

* Time: **O(n²)** — all pairs of starts.
* Space: **O(1)**
""",
            code=r"""
class ThreePartsMinimumCost {
public:
    int minimumCost(const std::vector<int>& nums) {
        int best = INT_MAX;
        for (int i = 1; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j) best = std::min(best, nums[0] + nums[i] + nums[j]);
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = Infinity; A.step('Try all starts for the second and third part.', A.arr('nums', a, { hl: { 0: 'ok' } })); for (let i = 1; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const s = a[0] + a[i] + a[j]; b = Math.min(b, s); A.step(`Parts start with ${a[0]}, ${a[i]}, ${a[j]}: cost ${s}.`, A.arr('nums', a, { hl: { 0: 'sel', [i]: 'cur', [j]: 'alt' } }), A.vars({ best: b })); } A.step(`Smallest cost: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Small numbers at the end', '[10,3,1,1]', () => run([10, 3, 1, 1]));
""",
        ),
        dict(
            name='Two smallest after the first',
            idea='The first element is fixed; the other two parts can begin anywhere after it.',
            approach=r"""
**Choose two starts.** Any two different positions after index 0 can be the starts of the second and third part. So add the two smallest of these elements.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class ThreePartsMinimumCost {
public:
    int minimumCost(const std::vector<int>& nums) {
        int first = INT_MAX, second = INT_MAX;
        for (int i = 1; i < std::ssize(nums); ++i) {
            if (nums[i] < first) {
                second = first;
                first = nums[i];
            } else second = std::min(second, nums[i]);
        }
        return nums[0] + first + second;
    }
};
""",
            trace=r"""
function run(a) {
  let p = Infinity, q = Infinity; const S = x => (x === Infinity ? '–' : x); A.step(`The first part starts with ${a[0]} in any case.`, A.arr('nums', a, { hl: { 0: 'ok' } })); for (let i = 1; i < a.length; i++) { const x = a[i]; let t; if (x < p) { q = p; p = x; t = 'the new smallest'; } else if (x < q) { q = x; t = 'the new second smallest'; } else t = 'not needed'; A.step(`${x} is ${t}.`, A.arr('nums', a, { hl: { 0: 'ok', [i]: t === 'not needed' ? 'bad' : 'cur' } }), A.vars({ smallest: S(p), second: S(q) })); } A.step(`${a[0]} + ${p} + ${q} = ${a[0] + p + q}.`, A.text('Result', a[0] + p + q, 'ok'));
}
A.scenario('Small numbers at the end', '[10,3,1,1]', () => run([10, 3, 1, 1]));
A.scenario('Six numbers', '[4,9,2,7,3,5]', () => run([4, 9, 2, 7, 3, 5]));
""",
        ),
    ],
)
