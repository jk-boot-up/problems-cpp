"""3151. Special Array I"""

PROBLEM = dict(
    num=3151,
    slug='special-array-i',
    title='Special Array I',
    diff='Easy',
    topic='Array',
    spec=r"""
An array is special if, of any two neighbours, one is even and the other odd. Return whether `nums` is special.

**Example**
```
[1]       → true
[2,1,4]   → true
[4,3,1,6] → false
```

**Constraints**
* `1 <= nums.length <= 100`
""",
    test=r"""
static SpecialArray solution;

TEST(examples) {
    expectTrue(solution.isArraySpecial({1}));
    expectTrue(solution.isArraySpecial({2, 1, 4}));
    expectFalse(solution.isArraySpecial({4, 3, 1, 6}));
}
""",
    versions=[
        dict(
            name='Compare with the expected pattern',
            idea='The first element fixes the parity of every other index.',
            approach=r"""
**Index and value together.** In a special array, value and index change their parity in step. So `nums[i] + i` has the same parity everywhere, namely that of `nums[0]`. Each element is tested on its own, without its neighbour.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SpecialArray {
public:
    bool isArraySpecial(const std::vector<int>& nums) {
        for (int i = 0; i < std::ssize(nums); ++i)
            if ((nums[i] + i) % 2 != nums[0] % 2) return false;
        return true;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  const p = x => (x % 2 ? 'odd' : 'even'), E = a.map((_, i) => p(a[0] + i)); A.step(`${a[0]} is ${p(a[0])}, which fixes the whole pattern.`, A.arr('nums', a, { hl: { 0: 'cur' } }), A.arr('expected', E)); for (let i = 0; i < a.length; i++) { const o = p(a[i]) === E[i]; A.step(`${a[i]} should be ${E[i]}: ${o ? 'correct' : 'wrong'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('expected', E, { hl: { [i]: 'cur' } })); if (!o) { A.step('Not special.', A.text('Result', false, 'bad')); return; } } A.step('Special.', A.text('Result', true, 'ok'));
}
A.scenario('Alternating', '[2,1,4,7,6]', () => run([2, 1, 4, 7, 6]));
A.scenario('Two even neighbours', '[4,3,8,6,1]', () => run([4, 3, 8, 6, 1]));
""",
        ),
        dict(
            name='Compare neighbouring parities',
            idea='Look at each pair of neighbours once.',
            approach=r"""
**One pass.** The first pair with equal parity decides. A single element has no neighbours and is special.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SpecialArray {
public:
    bool isArraySpecial(const std::vector<int>& nums) {
        for (int i = 1; i < std::ssize(nums); ++i)
            if (nums[i] % 2 == nums[i - 1] % 2) return false;
        return true;
    }
};
""",
            trace=r"""
function run(a) {
  A.step('Compare each element with the one before it.', A.arr('nums', a), A.arr('parity', a.map(x => (x % 2 ? 'odd' : 'even')))); for (let i = 1; i < a.length; i++) { const o = a[i] % 2 !== a[i - 1] % 2; A.step(`${a[i - 1]} and ${a[i]}: ${o ? 'different parity' : `both ${a[i] % 2 ? 'odd' : 'even'}`}.`, A.arr('nums', a, { hl: { [i - 1]: o ? 'ok' : 'bad', [i]: o ? 'ok' : 'bad' } })); if (!o) { A.step('Not special.', A.text('Result', false, 'bad')); return; } } A.step('Special.', A.text('Result', true, 'ok'));
}
A.scenario('Alternating', '[2,1,4,7,6]', () => run([2, 1, 4, 7, 6]));
A.scenario('Two even neighbours', '[4,3,8,6,1]', () => run([4, 3, 8, 6, 1]));
""",
        ),
    ],
)
