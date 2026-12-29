"""1979. Find Greatest Common Divisor of Array"""

PROBLEM = dict(
    num=1979,
    slug='find-greatest-common-divisor-of-array',
    title='Find Greatest Common Divisor of Array',
    diff='Easy',
    topic='Number Theory',
    spec=r"""
Return the greatest common divisor of the smallest and the largest number of the array.

**Example**
```
[2,5,6,9,10] → 2
[7,5,6,8,3]  → 1
[3,3]        → 3
```

**Constraints**
* up to `1000` numbers up to `1000`
""",
    test=r"""
static GcdOfArray solution;

TEST(examples) {
    expectEqual(2, solution.findGCD({2, 5, 6, 9, 10}));
    expectEqual(1, solution.findGCD({7, 5, 6, 8, 3}));
    expectEqual(3, solution.findGCD({3, 3}));
}
""",
    versions=[
        dict(
            name='Count down',
            idea='Test all possible divisors from the smallest number down.',
            approach=r"""
**Brute force.** A common divisor cannot be larger than the smaller number. 1 always fits.

* Time: **O(n + V)** — up to `V` divisors, the smallest number.
* Space: **O(1)**
""",
            code=r"""
class GcdOfArray {
public:
    int findGCD(const std::vector<int>& nums) {
        int min = *std::min_element(nums.begin(), nums.end());
        int max = *std::max_element(nums.begin(), nums.end());
        int divisor = min;
        while (min % divisor != 0 || max % divisor != 0) --divisor;
        return divisor;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  const m = Math.min(...a), M = Math.max(...a); A.step(`Smallest ${m}, largest ${M}.`, A.arr('nums', a, { hl: { [a.indexOf(m)]: 'ok', [a.indexOf(M)]: 'alt' } })); for (let d = m; d; d--) { const o = m % d === 0 && M % d === 0; A.step(`${d}: ${m} mod ${d} = ${m % d}, ${M} mod ${d} = ${M % d}.`, A.vars({ divisor: d, 'divides both': o })); if (o) { A.step('This is the largest common divisor.', A.vars({ gcd: d })); A.step(`${d}.`, A.text('Result', d, 'ok')); return; } } }
A.scenario('Common divisor', '[9,12,15]', () => run([9, 12, 15]));
A.scenario('No common divisor', '[7,5,6,8,3]', () => run([7, 5, 6, 8, 3]));
""",
        ),
        dict(
            name='Euclid with minimum and maximum',
            idea='Find the smallest and the largest number, then compute their greatest common divisor.',
            approach=r"""
**Euclid's algorithm.** `gcd(a, b) = gcd(b, a mod b)`, until the second number is 0. All other numbers of the array do not matter.

* Time: **O(n + log V)** — one pass, then a few divisions.
* Space: **O(1)**
""",
            code=r"""
class GcdOfArray {
public:
    int findGCD(const std::vector<int>& nums) {
        int min = nums[0], max = nums[0];
        for (int x : nums) {
            min = std::min(min, x);
            max = std::max(max, x);
        }
        while (min > 0) {
            int rest = max % min;
            max = min;
            min = rest;
        }
        return max;
    }
};
""",
            trace=r"""
function run(a) {
  let m = Math.min(...a), M = Math.max(...a); A.step('Only the smallest and the largest number matter.', A.arr('nums', a)); A.step(`Smallest ${m}, largest ${M}.`, A.arr('nums', a, { hl: { [a.indexOf(m)]: 'ok', [a.indexOf(M)]: 'alt' } })); while (m) { const r = M % m; A.step(`${M} mod ${m} = ${r}.`, A.vars({ a: M, b: m, remainder: r })); M = m; m = r; } A.step(`The remainder is 0, so ${M} divides both.`, A.vars({ gcd: M })); A.step(`${M}.`, A.text('Result', M, 'ok'));
}
A.scenario('Common divisor', '[18,24,30,42]', () => run([18, 24, 30, 42]));
A.scenario('No common divisor', '[7,5,6,8,3]', () => run([7, 5, 6, 8, 3]));
""",
        ),
    ],
)
