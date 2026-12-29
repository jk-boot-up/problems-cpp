"""974. Subarray Sums Divisible by K"""

PROBLEM = dict(
    num=974,
    slug='subarray-sums-divisible-by-k',
    title='Subarray Sums Divisible by K',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Return the number of non-empty contiguous subarrays whose sum is divisible by `k`.

**Example**
```
[4,5,0,-2,-3,1], k = 5 → 7
[5], k = 9             → 0
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`, `2 <= k <= 10^4`
""",
    test=r"""
static SubarraysDivisibleByK solution;

TEST(examples) {
    expectEqual(7, solution.subarraysDivByK({4, 5, 0, -2, -3, 1}, 5));
    expectEqual(0, solution.subarraysDivByK({5}, 9));
    expectEqual(2, solution.subarraysDivByK({-1, 2, 9}, 2));
    expectEqual(6, solution.subarraysDivByK({0, 0, 0}, 3));
}
""",
    versions=[
        dict(
            name='All subarrays',
            idea='Add up from every start and test each sum.',
            approach=r"""
**Brute force.** Keep a running sum for each start and count the ends where it is divisible.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**
""",
            code=r"""
class SubarraysDivisibleByK {
public:
    int subarraysDivByK(const std::vector<int>& nums, int k) {
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                if (sum % k == 0) ++total;
            }
        }
        return total;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let t = 0; A.step('Running sums from every start.', A.arr('nums', a)); a.forEach((_, i) => { let s = 0; const S = [], g = []; for (let j = i; j < a.length; j++) { s += a[j]; S.push(s); if (s % k === 0) g.push(j - i); } t += g.length; A.step(`From ${i}: ${g.length} sum${g.length === 1 ? '' : 's'} divisible by ${k}.`, A.arr('nums', a, { range: [i, a.length - 1] }), A.arr('running sums', S, { hl: Object.fromEntries(g.map(x => [x, 'ok'])) }), A.vars({ total: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[4,5,0,-2,-3,1], k = 5', () => run([4, 5, 0, -2, -3, 1], 5));
""",
        ),
        dict(
            name='Prefix remainders',
            idea='Two prefix sums with the same remainder enclose a sum divisible by k.',
            approach=r"""
**Equal remainders.** `(p[j] - p[i]) % k == 0` exactly if both prefixes have the same remainder. Count remainders while scanning; each earlier prefix with the current remainder adds one subarray. In C++, `%` can be negative, so add `k` and take the remainder once more.

* Time: **O(n)** — one pass.
* Space: **O(k)** — a counter per remainder.
""",
            code=r"""
class SubarraysDivisibleByK {
public:
    int subarraysDivByK(const std::vector<int>& nums, int k) {
        std::vector<int> seen(k);
        seen[0] = 1;
        int remainder = 0, total = 0;
        for (int x : nums) {
            remainder = ((remainder + x) % k + k) % k;
            total += seen[remainder]++;
        }
        return total;
    }
};
""",
            trace=r"""
function run(a, k) {
  const s = new Array(k).fill(0); s[0] = 1; let r = 0, t = 0; A.step('The empty prefix has remainder 0.', A.arr('nums', a), A.arr('prefixes per remainder', s)); a.forEach((x, i) => { const o = r; r = (((r + x) % k) + k) % k; const n = s[r]; t += n; s[r]++; A.step(`Remainder ${o} + (${x}) becomes ${r}. ${n} earlier prefix${n === 1 ? ' has' : 'es have'} the same: add ${n}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('prefixes per remainder', s, { hl: { [r]: n ? 'ok' : 'cur' } }), A.vars({ total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[4,5,0,-2,-3,1], k = 5', () => run([4, 5, 0, -2, -3, 1], 5));
A.scenario('Zeros', '[0,0,0], k = 3', () => run([0, 0, 0], 3));
""",
        ),
    ],
)
