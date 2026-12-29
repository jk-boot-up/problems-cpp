"""3432. Count Partitions with Even Sum Difference"""

PROBLEM = dict(
    num=3432,
    slug='count-partitions-with-even-sum-difference',
    title='Count Partitions with Even Sum Difference',
    diff='Easy',
    topic='Math',
    spec=r"""
A partition index `i` (`0 <= i < n - 1`) splits `nums` into two non-empty parts. Return for how many of them the difference of both sums is even.

**Example**
```
[10,10,3,7,6] → 4
[1,2,2]       → 0
[2,4,6,8]     → 3
```

**Constraints**
* `2 <= n <= 100`
""",
    test=r"""
static EvenPartitions solution;

TEST(examples) {
    expectEqual(4, solution.countPartitions({10, 10, 3, 7, 6}));
    expectEqual(0, solution.countPartitions({1, 2, 2}));
    expectEqual(3, solution.countPartitions({2, 4, 6, 8}));
}
""",
    versions=[
        dict(
            name='Add up both sides',
            idea='Compute both sums for each partition.',
            approach=r"""
**Brute force.** Add the left numbers and subtract the right ones.

* Time: **O(n²)** — `n - 1` partitions with `n` numbers.
* Space: **O(1)**
""",
            code=r"""
class EvenPartitions {
public:
    int countPartitions(const std::vector<int>& nums) {
        int count = 0;
        for (int i = 0; i < std::ssize(nums) - 1; ++i) {
            int difference = 0;
            for (int j = 0; j < std::ssize(nums); ++j) difference += j <= i ? nums[j] : -nums[j];
            if (difference % 2 == 0) ++count;
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let c = 0; const S = (x, y) => a.slice(x, y).reduce((p, q) => p + q, 0); A.step('Look at each partition.', A.arr('nums', a)); for (let i = 0; i < a.length - 1; i++) { const l = S(0, i + 1), r = S(i + 1), e = (l - r) % 2 === 0; if (e) c++; A.step(`${l} − ${r} = ${l - r}: ${e ? 'even' : 'odd'}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, j) => [j, j <= i ? 'ok' : 'alt'])) }), A.vars({ count: c })); } A.step(`${c} partition${c === 1 ? '' : 's'}.`, A.text('Result', c, c ? 'ok' : 'bad'));
}
A.scenario('Even total', '[10,10,3,7,6]', () => run([10, 10, 3, 7, 6]));
""",
        ),
        dict(
            name='Parity of the total',
            idea='Left minus right has the same parity as left plus right, which is always the total.',
            approach=r"""
**The position does not matter.** `L - R = (L + R) - 2R`, so the difference is even exactly if the total is even. Then all `n - 1` partitions count, otherwise none.

* Time: **O(n)** — one sum.
* Space: **O(1)**
""",
            code=r"""
class EvenPartitions {
public:
    int countPartitions(const std::vector<int>& nums) {
        int total = 0;
        for (int x : nums) total += x;
        return total % 2 == 0 ? static_cast<int>(nums.size()) - 1 : 0;
    }
};
""",
            trace=r"""
function run(a) {
  let t = 0; A.step('Add up all numbers.', A.arr('nums', a)); a.forEach((x, i) => { t += x; A.step(`+ ${x} = ${t}, ${t % 2 ? 'odd' : 'even'}.`, A.arr('nums', a, { hl: { [i]: x % 2 ? 'bad' : 'ok' } }), A.vars({ total: t })); }); const r = t % 2 ? 0 : a.length - 1; A.step(t % 2 ? 'An odd total can never be split into two sums of equal parity.' : `Every one of the ${r} partitions has an even difference.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Even total', '[10,10,3,7,6]', () => run([10, 10, 3, 7, 6]));
A.scenario('Odd total', '[1,2,2]', () => run([1, 2, 2]));
""",
        ),
    ],
)
