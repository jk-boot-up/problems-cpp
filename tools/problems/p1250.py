"""1250. Check If It Is a Good Array"""

PROBLEM = dict(
    num=1250,
    slug='check-if-it-is-a-good-array',
    title='Check If It Is a Good Array',
    diff='Hard',
    topic='Number Theory',
    spec=r"""
Multiply some of the numbers by any integers (also negative ones) and add them. Return whether the sum 1 is possible.

**Example**
```
[12,5,7,23] → true   (5 · 3 + 7 · (−2))
[29,6,10]   → true
[3,6]       → false
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`
""",
    test=r"""
static GoodArray solution;

TEST(examples) {
    expectTrue(solution.isGoodArray({12, 5, 7, 23}));
    expectTrue(solution.isGoodArray({29, 6, 10}));
    expectFalse(solution.isGoodArray({3, 6}));
    expectTrue(solution.isGoodArray({1}));
    expectTrue(solution.isGoodArray({6, 10, 15}));
}
""",
    versions=[
        dict(
            name='Search a common divisor',
            idea='If some number above 1 divides everything, the sum 1 is impossible.',
            approach=r"""
**Divisors of one number.** A common divisor must also divide the first number. Go through all its divisors `d > 1` in pairs `d` and `nums[0] / d` and test each one on the whole array. If one divides all numbers, every sum is a multiple of it. If none does, the greatest common divisor is 1.

* Time: **O(√V + n · D)** — `V` is the first number and `D` the number of its divisors.
* Space: **O(1)**
""",
            code=r"""
class GoodArray {
public:
    bool isGoodArray(const std::vector<int>& nums) {
        int first = nums[0];
        if (first == 1) return true;
        if (dividesAll(nums, first)) return false;
        for (int d = 2; static_cast<long long>(d) * d <= first; ++d)
            if (first % d == 0 && (dividesAll(nums, d) || dividesAll(nums, first / d))) return false;
        return true;
    }

private:
    bool dividesAll(const std::vector<int>& nums, int d) {
        for (int x : nums)
            if (x % d != 0) return false;
        return true;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  const f = a[0]; A.step(`A common divisor must divide ${f}.`, A.arr('nums', a, { hl: { 0: 'cur' } })); const D = [f]; for (let d = 2; d * d <= f; d++) if (f % d === 0) D.push(d, ...(d * d === f ? [] : [f / d])); A.step(`Divisors of ${f} above 1.`, A.arr('divisors', D, { noIdx: true })); for (let i = 0; i < D.length; i++) { const d = D[i], k = a.findIndex(x => x % d); A.step(k < 0 ? `${d} divides all numbers.` : `${d} does not divide ${a[k]}.`, A.arr('nums', a, { hl: k < 0 ? Object.fromEntries(a.map((_, j) => [j, 'bad'])) : { [k]: 'ok' } }), A.arr('divisors', D, { noIdx: true, hl: { [i]: 'cur' } })); if (k < 0) { A.step(`All sums are multiples of ${d}.`, A.vars({ divisor: d })); A.step('Not good.', A.text('Result', false, 'bad')); return; } } A.step('There is no common divisor above 1.', A.text('Result', true, 'ok'));
}
A.scenario('Only together coprime', '[6,10,15]', () => run([6, 10, 15]));
A.scenario('Common divisor', '[12,18,30]', () => run([12, 18, 30]));
""",
        ),
        dict(
            name='Greatest common divisor',
            idea='The sums that can be formed are exactly the multiples of the greatest common divisor.',
            approach=r"""
**Bézout's identity.** With factors `x, y`, the sums `a·x + b·y` are exactly the multiples of `gcd(a, b)`; the same holds for more numbers. So 1 is possible if and only if the greatest common divisor of all numbers is 1. Stop as soon as it becomes 1.

* Time: **O(n + log V)** — the divisor only gets smaller, so all steps of the Euclidean algorithm together are few.
* Space: **O(1)**
""",
            code=r"""
class GoodArray {
public:
    bool isGoodArray(const std::vector<int>& nums) {
        int gcd = 0;
        for (int x : nums) {
            while (x > 0) {
                int rest = gcd % x;
                gcd = x;
                x = rest;
            }
            if (gcd == 1) return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(a) {
  let g = 0; A.step('Compute the greatest common divisor of all numbers.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let x = a[i]; const o = g, S = []; while (x) { S.push(`${g} mod ${x} = ${g % x}`); [g, x] = [x, g % x]; } A.step(i ? `gcd(${o}, ${a[i]}) = ${g}.` : `Begin with ${g}.`, A.arr('nums', a, { hl: { [i]: g === 1 ? 'ok' : 'cur' } }), A.arr('steps', i ? S : [], { noIdx: true }), A.vars({ gcd: g })); if (g === 1) { A.step('Every whole number is a multiple of 1, also 1 itself.', A.vars({ gcd: 1 })); A.step('Good.', A.text('Result', true, 'ok')); return; } } A.step(`All sums are multiples of ${g}.`, A.vars({ gcd: g })); A.step('Not good.', A.text('Result', false, 'bad'));
}
A.scenario('Only together coprime', '[6,10,15]', () => run([6, 10, 15]));
A.scenario('Common divisor', '[12,18,30]', () => run([12, 18, 30]));
""",
        ),
    ],
)
