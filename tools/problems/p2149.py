"""2149. Rearrange Array Elements by Sign"""

PROBLEM = dict(
    num=2149,
    slug='rearrange-array-elements-by-sign',
    title='Rearrange Array Elements by Sign',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
`nums` has equally many positive and negative numbers. Return an array that starts with a positive number and alternates the signs, keeping the order within each sign.

**Example**
```
[3,1,-2,-5,2,-4] → [3,-2,1,-5,2,-4]
[-1,1]           → [1,-1]
```

**Constraints**
* `2 <= nums.length <= 2 * 10^5`
""",
    test=r"""
static RearrangeBySign solution;

TEST(examples) {
    expectEqual({3, -2, 1, -5, 2, -4}, solution.rearrangeArray({3, 1, -2, -5, 2, -4}));
    expectEqual({1, -1}, solution.rearrangeArray({-1, 1}));
    expectEqual({5, -1, 6, -2}, solution.rearrangeArray({-1, -2, 5, 6}));
}
""",
    versions=[
        dict(
            name='Separate, then merge',
            idea='Collect both signs in lists and take from them in turn.',
            approach=r"""
**Two lists.** Easy to extend when the numbers of positive and negative values differ: append the rest at the end.

* Time: **O(n)** — two passes.
* Space: **O(n)** — lists and result.
""",
            code=r"""
class RearrangeBySign {
public:
    std::vector<int> rearrangeArray(const std::vector<int>& nums) {
        std::vector<int> positive;
        std::vector<int> negative;
        for (int x : nums) (x > 0 ? positive : negative).push_back(x);
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(positive); ++i) {
            out[2 * i] = positive[i];
            out[2 * i + 1] = negative[i];
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const p = [], n = [], o = []; A.step('Collect the numbers by sign.', A.arr('nums', a)); a.forEach((x, i) => { (x > 0 ? p : n).push(x); A.step(`${x} is ${x > 0 ? 'positive' : 'negative'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('positive', p), A.arr('negative', n)); }); p.forEach((x, i) => { o.push(x, n[i]); A.step(`Take ${x} and ${n[i]}.`, A.arr('positive', p, { hl: { [i]: 'ok' } }), A.arr('negative', n, { hl: { [i]: 'alt' } }), A.arr('result', o)); }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Mixed order', '6 numbers', () => run([3, 1, -2, -5, 2, -4]));
""",
        ),
        dict(
            name='Two write positions',
            idea='Positive numbers go to the even places, negative ones to the odd places.',
            approach=r"""
**Write directly.** One pointer starts at 0, the other at 1; both advance by two. Reading from left to right preserves the order.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
""",
            code=r"""
class RearrangeBySign {
public:
    std::vector<int> rearrangeArray(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        int positive = 0, negative = 1;
        for (int x : nums) {
            if (x > 0) {
                out[positive] = x;
                positive += 2;
            } else {
                out[negative] = x;
                negative += 2;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const o = a.map(() => ''); let p = 0, n = 1; A.step('Even places are for positive, odd ones for negative numbers.', A.arr('nums', a), A.arr('result', o)); a.forEach((x, i) => { const k = x > 0 ? p : n; o[k] = x; if (x > 0) p += 2; else n += 2; A.step(`${x} goes to place ${k}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('result', o, { hl: { [k]: x > 0 ? 'ok' : 'alt' } })); }); A.step('The signs alternate.', A.arr('Result', o));
}
A.scenario('Mixed order', '6 numbers', () => run([3, 1, -2, -5, 2, -4]));
A.scenario('Negative numbers first', '4 numbers', () => run([-1, -2, 5, 6]));
""",
        ),
    ],
)
