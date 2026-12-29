"""1524. Number of Sub-arrays With Odd Sum"""

PROBLEM = dict(
    num=1524,
    slug='number-of-sub-arrays-with-odd-sum',
    title='Number of Sub-arrays With Odd Sum',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Return the number of subarrays with an odd sum, modulo `10^9 + 7`.

**Example**
```
[1,3,5]         → 4
[2,4,6]         → 0
[1,2,3,4,5,6,7] → 16
```

**Constraints**
* `1 <= arr.length <= 10^5`
""",
    test=r"""
static OddSumSubarrays solution;

TEST(examples) {
    expectEqual(4, solution.numOfSubarrays({1, 3, 5}));
    expectEqual(0, solution.numOfSubarrays({2, 4, 6}));
    expectEqual(16, solution.numOfSubarrays({1, 2, 3, 4, 5, 6, 7}));
}
""",
    versions=[
        dict(
            name='Add up from each start',
            idea='Extend every subarray and test its sum.',
            approach=r"""
**Brute force.** Only the parity is needed, so flip a flag for each odd number.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
""",
            code=r"""
class OddSumSubarrays {
public:
    int numOfSubarrays(const std::vector<int>& arr) {
        long long total = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            int parity = 0;
            for (int j = i; j < std::ssize(arr); ++j) {
                parity = (parity + arr[j]) % 2;
                total += parity;
            }
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let t = 0; A.step('Extend subarrays from every start.', A.arr('arr', a)); a.forEach((_, i) => { let s = 0; const S = a.map((x, j) => (j < i ? '' : (s += x))), n = S.filter(x => x !== '' && x % 2).length; t += n; A.step(`From index ${i}: ${n} odd sum${n === 1 ? '' : 's'}.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('sum up to here', S, { hl: Object.fromEntries(S.map((x, j) => [j, x !== '' && x % 2 ? 'ok' : ''])) }), A.vars({ total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('Mixed numbers', '[2,1,4,3,6]', () => run([2, 1, 4, 3, 6]));
""",
        ),
        dict(
            name='Count prefix parities',
            idea='A subarray sum is odd if exactly one of its two prefix sums is odd.',
            approach=r"""
**Two counters.** Count how many prefix sums so far are even and odd (the empty prefix is even). If the current one is odd, each even one before it gives an odd subarray, and vice versa.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
""",
            code=r"""
class OddSumSubarrays {
public:
    int numOfSubarrays(const std::vector<int>& arr) {
        long long total = 0;
        std::vector<int> seen = {1, 0};
        int parity = 0;
        for (int x : arr) {
            parity = (parity + x) % 2;
            total += seen[1 - parity];
            ++seen[parity];
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
""",
            trace=r"""
function run(a) {
  let e = 1, o = 0, s = 0, t = 0; A.step('The empty prefix has the even sum 0.', A.arr('arr', a), A.vars({ 'even prefixes': 1, 'odd prefixes': 0 })); a.forEach((x, i) => { s += x; const d = s % 2, g = d ? e : o; t += g; if (d) o++; else e++; A.step(`Prefix sum ${s} is ${d ? 'odd' : 'even'}: with ${g} ${d ? 'even' : 'odd'} prefix${g === 1 ? '' : 'es'} before it, add ${g}.`, A.arr('arr', a, { range: [0, i], hl: { [i]: 'cur' } }), A.vars({ 'even prefixes': e, 'odd prefixes': o, total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('Only odd numbers', '[1,3,5]', () => run([1, 3, 5]));
A.scenario('Mixed numbers', '[2,1,4,3,6]', () => run([2, 1, 4, 3, 6]));
""",
        ),
    ],
)
