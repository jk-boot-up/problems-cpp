"""1814. Count Nice Pairs in an Array"""

PROBLEM = dict(
    num=1814,
    slug='count-nice-pairs-in-an-array',
    title='Count Nice Pairs in an Array',
    diff='Medium',
    topic='Hashmap',
    spec=r"""
`rev(x)` reverses the digits of `x` (rev(120) = 21). Count the pairs `i < j` with `nums[i] + rev(nums[j]) == nums[j] + rev(nums[i])`, modulo `10^9 + 7`.

**Example**
```
[42,11,1,97]     → 2
[13,10,35,24,76] → 4
```

**Constraints**
* `1 <= n <= 10^5`, numbers up to `10^9`
""",
    test=r"""
static NicePairs solution;

TEST(examples) {
    expectEqual(2, solution.countNicePairs({42, 11, 1, 97}));
    expectEqual(4, solution.countNicePairs({13, 10, 35, 24, 76}));
    expectEqual(0, solution.countNicePairs({12}));
}
""",
    versions=[
        dict(
            name='Test all pairs',
            idea='Check the condition for each pair directly.',
            approach=r"""
**Brute force.** The reversed numbers are computed once in advance.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the reversed numbers.
""",
            code=r"""
class NicePairs {
public:
    int countNicePairs(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> reversed(n);
        for (int i = 0; i < n; ++i)
            for (int rest = nums[i]; rest > 0; rest /= 10) reversed[i] = 10 * reversed[i] + rest % 10;
        long long pairs = 0;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                if (nums[i] + reversed[j] == nums[j] + reversed[i]) ++pairs;
        return static_cast<int>(pairs % 1'000'000'007);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const R = a.map(x => +[...String(x)].reverse().join('')); let p = 0; A.step('Reverse all numbers.', A.arr('nums', a), A.arr('reversed', R)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const x = a[i] + R[j], y = a[j] + R[i], o = x === y; if (o) p++; A.step(`${a[i]} + ${R[j]} = ${x}, ${a[j]} + ${R[i]} = ${y}: ${o ? 'nice' : 'not nice'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.arr('reversed', R, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.vars({ pairs: p })); } A.step(`${p} nice pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two pairs', '[42,11,1,97]', () => run([42, 11, 1, 97]));
""",
        ),
        dict(
            name='Separate both sides',
            idea='Move everything that belongs to one index to one side: x − rev(x) must be equal.',
            approach=r"""
**Rearranged condition.** It is the same as `nums[i] - rev(nums[i]) == nums[j] - rev(nums[j])`. So compute this difference for each number and count equal ones with a map: each number forms a pair with all earlier ones of the same difference.

* Time: **O(n · d)** — `d` is the number of digits, at most ten.
* Space: **O(n)** — the map.
""",
            code=r"""
class NicePairs {
public:
    int countNicePairs(const std::vector<int>& nums) {
        MyHashMap<int, int> seen;
        long long pairs = 0;
        for (int x : nums) {
            int reversed = 0;
            for (int rest = x; rest > 0; rest /= 10) reversed = 10 * reversed + rest % 10;
            int before = seen.getOrDefault(x - reversed, 0);
            pairs += before;
            seen[x - reversed] = before + 1;
        }
        return static_cast<int>(pairs % 1'000'000'007);
    }
};
""",
            trace=r"""
function run(a) {
  const M = {}, D = a.map(() => ''); let p = 0; A.step('Compute x − rev(x) for each number.', A.arr('nums', a)); a.forEach((x, i) => { const r = +[...String(x)].reverse().join(''), d = x - r, b = M[d] || 0; D[i] = d; p += b; M[d] = b + 1; A.step(`${x} − ${r} = ${d}: ${b} earlier number${b === 1 ? '' : 's'} with the same difference.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('difference', D, { hl: Object.fromEntries(D.map((y, j) => [j, y === d ? 'ok' : ''])) }), A.map('count', M, { hl: d }), A.vars({ pairs: p })); }); A.step(`${p} nice pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two pairs', '[42,11,1,97]', () => run([42, 11, 1, 97]));
A.scenario('Four pairs', '[13,10,35,24,76]', () => run([13, 10, 35, 24, 76]));
""",
        ),
    ],
)
