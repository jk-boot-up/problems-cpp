"""2563. Count the Number of Fair Pairs"""

PROBLEM = dict(
    num=2563,
    slug='count-the-number-of-fair-pairs',
    title='Count the Number of Fair Pairs',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Return the number of pairs `i < j` with `lower <= nums[i] + nums[j] <= upper`.

**Example**
```
[0,1,7,4,4,5], lower = 3, upper = 6 → 6
[1,7,9,2,5], lower = 11, upper = 11 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static CountFairPairs solution;

TEST(examples) {
    expectEqual(6LL, solution.countFairPairs({0, 1, 7, 4, 4, 5}, 3, 6));
    expectEqual(1LL, solution.countFairPairs({1, 7, 9, 2, 5}, 11, 11));
    expectEqual(0LL, solution.countFairPairs({3}, 0, 10));
    expectEqual(3LL, solution.countFairPairs({-1, -1, -1}, -2, -2));
}
""",
    versions=[
        dict(
            name='Test all pairs',
            idea='Compute every sum.',
            approach=r"""
**Brute force.** Two loops; the sums need `long long` only near the limits of `int`, which `2 · 10^9` does not exceed.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class CountFairPairs {
public:
    long long countFairPairs(const std::vector<int>& nums, int lower, int upper) {
        long long pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = 0; j < i; ++j) {
                int sum = nums[i] + nums[j];
                if (lower <= sum && sum <= upper) ++pairs;
            }
        }
        return pairs;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, lo, up) {
  let p = 0; A.step('Test each number with all before it.', A.arr('nums', a), A.vars({ lower: lo, upper: up })); for (let i = 1; i < a.length; i++) { const h = { [i]: 'cur' }; let c = 0; for (let j = 0; j < i; j++) { const o = a[i] + a[j] >= lo && a[i] + a[j] <= up; h[j] = o ? 'ok' : 'bad'; if (o) c++; } p += c; A.step(`${a[i]} has ${c} fair partner${c === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: h }), A.vars({ pairs: p })); } A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Six numbers', 'sum from 3 to 6', () => run([0, 1, 7, 4, 4, 5], 3, 6));
""",
        ),
        dict(
            name='Count pairs below a limit twice',
            idea='Pairs with a sum in the range = pairs up to upper minus pairs below lower.',
            approach=r"""
**Sort, then two pointers.** The order of indices does not matter for a pair. To count pairs with a sum of at most `limit`, put one pointer at each end: if the sum of both is small enough, the left element fits with everything up to the right pointer; move left. Otherwise move right.

* Time: **O(n log n)** — sorting, then two linear passes.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class CountFairPairs {
public:
    long long countFairPairs(std::vector<int> nums, int lower, int upper) {
        std::sort(nums.begin(), nums.end());
        return countUpTo(nums, upper) - countUpTo(nums, lower - 1LL);
    }

private:
    long long countUpTo(const std::vector<int>& nums, long long limit) {
        long long pairs = 0;
        for (int l = 0, r = std::ssize(nums) - 1; l < r;) {
            if (static_cast<long long>(nums[l]) + nums[r] <= limit) pairs += r - l++;
            else --r;
        }
        return pairs;
    }
};
""",
            trace=r"""
function run(a, lo, up) {
  a = a.slice().sort((x, y) => x - y); A.step('Sort the numbers.', A.arr('nums', a), A.vars({ lower: lo, upper: up })); const f = m => { let p = 0, l = 0, r = a.length - 1; while (l < r) { const s = a[l] + a[r], o = s <= m; if (o) p += r - l; A.step(`Sum at most ${m}: ${a[l]} + ${a[r]} = ${s}, ${o ? `fits, so ${r - l} pair${r - l > 1 ? 's' : ''} with ${a[l]}` : 'too large'}.`, A.arr('nums', a, { range: [l, r], hl: { [l]: o ? 'ok' : 'cur', [r]: o ? 'ok' : 'bad' } }), A.vars({ pairs: p })); if (o) l++; else r--; } return p; }; const u = f(up), v = f(lo - 1); A.step(`${u} pairs up to ${up}, ${v} of them below ${lo}.`, A.vars({ 'up to upper': u, 'below lower': v })); A.step(`${u} − ${v} = ${u - v}.`, A.text('Result', u - v, 'ok'));
}
A.scenario('Six numbers', 'sum from 3 to 6', () => run([0, 1, 7, 4, 4, 5], 3, 6));
A.scenario('One exact sum', 'sum 11', () => run([1, 7, 9, 2, 5], 11, 11));
""",
        ),
    ],
)
