"""673. Number of Longest Increasing Subsequence"""

PROBLEM = dict(
    num=673,
    slug='number-of-longest-increasing-subsequence',
    title='Number of Longest Increasing Subsequence',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Return the number of **longest strictly increasing** subsequences of `nums`.

**Example**
```
[1,3,5,4,7] → 2   ([1,3,4,7] and [1,3,5,7])
[2,2,2,2,2] → 5   (each single element)
```

**Constraints**
* `1 <= nums.length <= 2000`
""",
    test=r"""
static NumberOfLIS solution;

TEST(examples) {
    expectEqual(2, solution.findNumberOfLIS({1, 3, 5, 4, 7}));
    expectEqual(5, solution.findNumberOfLIS({2, 2, 2, 2, 2}));
    expectEqual(3, solution.findNumberOfLIS({1, 2, 4, 3, 5, 4, 7, 2}));
    expectEqual(1, solution.findNumberOfLIS({7}));
}
""",
    versions=[
        dict(
            name='Try all subsequences',
            idea='Extend each increasing subsequence and count the longest ones.',
            approach=r"""
**Backtracking.** Every increasing subsequence is built once. A longer one resets the counter, an equally long one increases it.

* Time: **O(2ⁿ)** — for increasing numbers.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class NumberOfLIS {
    int longest = 0;
    int count = 0;

public:
    int findNumberOfLIS(const std::vector<int>& nums) {
        longest = count = 0;
        for (int i = 0; i < std::ssize(nums); ++i) extend(nums, i, 1);
        return count;
    }

private:
    void extend(const std::vector<int>& nums, int last, int length) {
        if (length > longest) {
            longest = length;
            count = 0;
        }
        if (length == longest) ++count;
        for (int i = last + 1; i < std::ssize(nums); ++i)
            if (nums[i] > nums[last]) extend(nums, i, length + 1);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  let l = 0, c = 0; A.step('Build all increasing subsequences.', A.arr('nums', a)); const f = P => { const n = P.length > l; if (n) { l = P.length; c = 0; } const e = P.length === l; if (e) c++; A.step(`${P.map(i => a[i]).join(', ')}: ${n ? 'longer than all before' : e ? 'equally long' : 'shorter'}.`, A.arr('nums', a, { hl: Object.fromEntries(P.map(i => [i, e ? 'ok' : 'sel'])) }), A.vars({ longest: l, count: c })); for (let i = P.at(-1) + 1; i < a.length; i++) if (a[i] > a[P.at(-1)]) f([...P, i]); }; a.forEach((_, i) => f([i])); A.step(`${c} of length ${l}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two ways', '[1,3,5,4,7]', () => run([1, 3, 5, 4, 7]));
A.scenario('Equal numbers', '[2,2,2]', () => run([2, 2, 2]));
""",
        ),
        dict(
            name='Length and count DP',
            idea='Alongside the LIS length ending at each index, keep how many subsequences achieve it.',
            approach=r"""
**Two arrays.** `len[i]` is the longest increasing subsequence ending at `i`, `cnt[i]` how many reach that length. For each `j < i` with
`nums[j] < nums[i]`: a longer chain `len[j] + 1 > len[i]` replaces the count with `cnt[j]`; an equal one adds `cnt[j]`. Finally add up the
counts of all positions whose length is the maximum.

* Time: **O(n²)** — each number is compared with all numbers before it.
* Space: **O(n)** — a length and a counter per number.
""",
            code=r"""
class NumberOfLIS {
public:
    int findNumberOfLIS(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = 0, total = 0;
        std::vector<int> len(n);
        std::vector<int> cnt(n);
        for (int i = 0; i < n; ++i) {
            len[i] = 1;
            cnt[i] = 1;
            for (int j = 0; j < i; ++j) {
                if (nums[j] >= nums[i]) continue;
                if (len[j] + 1 > len[i]) {
                    len[i] = len[j] + 1;
                    cnt[i] = cnt[j];
                } else if (len[j] + 1 == len[i]) cnt[i] += cnt[j];
            }
            if (len[i] > best) {
                best = len[i];
                total = cnt[i];
            } else if (len[i] == best) total += cnt[i];
        }
        return total;
    }
};
""",
            trace=r"""
function run(nums) {
  const n = nums.length, len = new Array(n).fill(1), cnt = new Array(n).fill(1);
  A.step('len[i]: longest increasing subsequence ending at i. cnt[i]: how many reach that length.', A.arr('nums', nums), A.arr('len', len), A.arr('cnt', cnt));
  for (let i = 1; i < n; i++) {
    const hl = { [i]: 'ok' };
    for (let j = 0; j < i; j++) { if (nums[j] >= nums[i]) continue; hl[j] = 'cur'; if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; cnt[i] = cnt[j]; } else if (len[j] + 1 === len[i]) cnt[i] += cnt[j]; }
    A.step(`${nums[i]}: extends the smaller values before it (orange). len = ${len[i]}, ways = ${cnt[i]}.`, A.arr('nums', nums, { hl }), A.arr('len', len, { hl: { [i]: 'ok' } }), A.arr('cnt', cnt, { hl: { [i]: 'ok' } }));
  }
  const best = Math.max(...len), total = cnt.reduce((s, c, i) => s + (len[i] === best ? c : 0), 0);
  A.step(`The longest length is ${best}. Add the counts where len = ${best}: ${total}.`, A.arr('len', len, { hl: Object.fromEntries(len.map((l, i) => [i, l === best ? 'ok' : 'dim'])) }), A.text('Result', total, 'ok'));
}
A.scenario('Example', '[1,3,5,4,7]', () => run([1, 3, 5, 4, 7]));
A.scenario('Three ways', '[1,2,4,3,5,4,7,2]', () => run([1, 2, 4, 3, 5, 4, 7, 2]));
""",
        ),
    ],
)
