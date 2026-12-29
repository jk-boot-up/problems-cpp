"""795. Number of Subarrays with Bounded Maximum"""

PROBLEM = dict(
    num=795,
    slug='number-of-subarrays-with-bounded-maximum',
    title='Number of Subarrays with Bounded Maximum',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Return the number of non-empty subarrays whose maximum lies in `[left, right]`.

**Example**
```
[2,1,4,3], left = 2, right = 3   → 3
[2,9,2,5,6], left = 2, right = 8 → 7
```

**Constraints**
* up to `10^5` numbers up to `10^9`
""",
    test=r"""
static BoundedMaximum solution;

TEST(examples) {
    expectEqual(3, solution.numSubarrayBoundedMax({2, 1, 4, 3}, 2, 3));
    expectEqual(7, solution.numSubarrayBoundedMax({2, 9, 2, 5, 6}, 2, 8));
    expectEqual(0, solution.numSubarrayBoundedMax({1, 1, 9}, 2, 8));
}
""",
    versions=[
        dict(
            name='All subarrays',
            idea='Extend from each start and keep the maximum.',
            approach=r"""
**Brute force.** Stop as soon as the maximum is above `right`.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
""",
            code=r"""
class BoundedMaximum {
public:
    int numSubarrayBoundedMax(const std::vector<int>& nums, int left, int right) {
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int max = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                max = std::max(max, nums[j]);
                if (max > right) break;
                if (max >= left) ++total;
            }
        }
        return total;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, l, r) {
  let t = 0; A.step(`The maximum must be between ${l} and ${r}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let m = 0; for (let j = i; j < a.length; j++) { m = Math.max(m, a[j]); const o = m >= l && m <= r; if (o) t++; A.step(`${i} to ${j}: maximum ${m}${o ? ', counted' : m > r ? ', too large: stop' : ', too small'}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: o ? 'ok' : 'bad' } }), A.vars({ total: t })); if (m > r) break; } } A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('A number that is too large', '2 to 8', () => run([2, 9, 2, 5, 6], 2, 8));
""",
        ),
        dict(
            name='Difference of two counts',
            idea='Count the subarrays with a maximum of at most right, and subtract those below left.',
            approach=r"""
**Simpler question.** The number of subarrays with all numbers up to a limit is easy: at each end, add the length of the current run of allowed numbers. The answer is `atMost(right) - atMost(left - 1)`.

* Time: **O(n)** — two passes.
* Space: **O(1)**
""",
            code=r"""
class BoundedMaximum {
public:
    int numSubarrayBoundedMax(const std::vector<int>& nums, int left, int right) {
        return atMost(nums, right) - atMost(nums, left - 1);
    }

private:
    int atMost(const std::vector<int>& nums, int limit) {
        int total = 0, run = 0;
        for (int x : nums) {
            run = x <= limit ? run + 1 : 0;
            total += run;
        }
        return total;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, l, r) {
  A.step('Count two simpler things and subtract.', A.arr('nums', a)); const f = m => { let t = 0, u = 0; a.forEach((x, i) => { u = x <= m ? u + 1 : 0; t += u; A.step(`Limit ${m}, end ${i}: ${u} subarray${u === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(u).keys()].map(k => [i - k, 'ok'])), ...(u ? {} : { [i]: 'bad' }) } }), A.vars({ limit: m, total: t })); }); return t; }; const x = f(r), y = f(l - 1); A.step(`${x} − ${y} = ${x - y}.`, A.text('Result', x - y, 'ok'));
}
A.scenario('A number that is too large', '2 to 8', () => run([2, 9, 2, 5, 6], 2, 8));
""",
        ),
        dict(
            name='Two positions decide',
            idea='For each end, only the last number that is too large and the last one that is large enough matter.',
            approach=r"""
**Count by the end.** Let the subarray end at `i`. It must begin after the last number above `right` (`tooLarge`), and it must contain a number that is at least `left`, so it begins at or before the last such position (`enough`). This gives `enough - tooLarge` starts. A number that is too large sets both to `i`, so nothing is counted.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class BoundedMaximum {
public:
    int numSubarrayBoundedMax(const std::vector<int>& nums, int left, int right) {
        int total = 0, tooLarge = -1, enough = -1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] > right) tooLarge = i;
            if (nums[i] >= left) enough = i;
            total += enough - tooLarge;
        }
        return total;
    }
};
""",
            trace=r"""
function run(a, l, r) {
  let t = 0, b = -1, e = -1; A.step(`The maximum must be between ${l} and ${r}.`, A.arr('nums', a), A.vars({ tooLarge: b, enough: e })); a.forEach((x, i) => { if (x > r) b = i; if (x >= l) e = i; t += e - b; A.step(`${x} is ${x > r ? 'too large' : x >= l ? 'in the range' : 'small'}: ${e - b} start${e - b === 1 ? '' : 's'}${e > b ? ` from ${b + 1} to ${e}` : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(e - b).keys()].map(k => [b + 1 + k, 'ok'])), [b]: 'bad', ...(e < i ? { [i]: 'cur' } : {}) } }), A.vars({ tooLarge: b, enough: e, total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('A number that is too large', '2 to 8', () => run([2, 9, 2, 5, 6], 2, 8));
A.scenario('Small numbers between', '3 to 5', () => run([1, 4, 1, 1, 5, 2, 7, 1], 3, 5));
""",
        ),
    ],
)
