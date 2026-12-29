"""2239. Find Closest Number to Zero"""

PROBLEM = dict(
    num=2239,
    slug='find-closest-number-to-zero',
    title='Find Closest Number to Zero',
    diff='Easy',
    topic='Array',
    spec=r"""
Return the number closest to 0; if two are equally close, return the larger one.

**Example**
```
[-4,-2,1,4,8] → 1
[2,-1,1]      → 1
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static ClosestToZero solution;

TEST(examples) {
    expectEqual(1, solution.findClosestNumber({-4, -2, 1, 4, 8}));
    expectEqual(1, solution.findClosestNumber({2, -1, 1}));
    expectEqual(-3, solution.findClosestNumber({-3, 5, -7}));
}
""",
    versions=[
        dict(
            name='Sort by distance',
            idea='Put the numbers in the wanted order and take the first.',
            approach=r"""
**Comparator.** Sort by absolute value, then by the number in falling order. More work than necessary, but the rule is written down directly.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class ClosestToZero {
public:
    int findClosestNumber(const std::vector<int>& nums) {
        std::vector<int> list = nums;
        std::stable_sort(list.begin(), list.end(),
                         [](int a, int b) { return std::abs(a) != std::abs(b) ? std::abs(a) < std::abs(b) : a > b; });
        return list.front();
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const s = a.slice(); A.step('Sort by insertion: closer numbers first, larger ones first in a tie.', A.arr('nums', a)); const c = (x, y) => Math.abs(x) - Math.abs(y) || y - x; for (let i = 1; i < s.length; i++) { let j = i; const x = s[i]; while (j && c(x, s[j - 1]) < 0) { s[j] = s[j - 1]; j--; } s[j] = x; A.step(`Insert ${x} at place ${j}.`, A.arr('sorted part', s, { range: [0, i], hl: { [j]: 'cur' } })); } A.step(`The first one is ${s[0]}.`, A.arr('sorted', s, { hl: { 0: 'ok' } })); A.step(`Closest: ${s[0]}.`, A.text('Result', s[0], 'ok'));
}
A.scenario('Several signs', '[4,-4,8,-2,1]', () => run([4, -4, 8, -2, 1]));
""",
        ),
        dict(
            name='One pass with two criteria',
            idea='Compare the absolute values, and for a tie the numbers themselves.',
            approach=r"""
**Keep the best.** A number replaces the best one if its absolute value is smaller, or equal and the number is larger.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class ClosestToZero {
public:
    int findClosestNumber(const std::vector<int>& nums) {
        int best = nums[0];
        for (int x : nums) {
            int a = std::abs(x), b = std::abs(best);
            if (a < b || (a == b && x > best)) best = x;
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let b = a[0]; A.step(`Start with ${b}.`, A.arr('nums', a, { hl: { 0: 'ok' } }), A.vars({ best: b })); a.forEach((x, i) => { if (!i) return; const p = Math.abs(x), q = Math.abs(b), w = p < q || (p === q && x > b), t = p === q ? `equally close${w ? ', but larger' : ', not larger'}` : p < q ? 'closer' : 'further away'; const o = b; if (w) b = x; A.step(`${x} is ${t} compared with ${o}.`, A.arr('nums', a, { hl: { [i]: w ? 'ok' : 'bad' } }), A.vars({ best: b })); }); A.step(`Closest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Several signs', '[-4,-2,1,4,8]', () => run([-4, -2, 1, 4, 8]));
A.scenario('A tie', '[2,-1,1]', () => run([2, -1, 1]));
""",
        ),
    ],
)
