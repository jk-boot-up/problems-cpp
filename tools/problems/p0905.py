"""905. Sort Array By Parity"""

PROBLEM = dict(
    num=905,
    slug='sort-array-by-parity',
    title='Sort Array By Parity',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Move all even numbers of `nums` to the front, followed by all odd ones. Any order inside the two parts is accepted.

**Example**
```
[3,1,2,4] → [2,4,1,3] (or another valid order)
```

**Constraints**
* `1 <= nums.length <= 5000`
""",
    test=r"""
static SortArrayByParity solution;

static void check(const std::vector<int>& nums) {
    std::vector<int> out = solution.sortArrayByParity(nums);
    bool odd = false;
    for (int x : out) {
        if (x % 2 != 0) odd = true;
        else expectFalse(odd);
    }
    std::vector<int> a = nums;
    std::vector<int> b = out;
    std::sort(a.begin(), a.end());
    std::sort(b.begin(), b.end());
    expectEqual(a, b);
}

TEST(examples) {
    check({3, 1, 2, 4});
    check({0});
    check({1, 3, 5});
    check({2, 7, 0, 9, 9, 4});
}
""",
    versions=[
        dict(
            name='Two passes into a new array',
            idea='Copy the even numbers first, then the odd ones.',
            approach=r"""
**Stable copy.** Both parts keep their original order, at the cost of a second array.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the new array.
""",
            code=r"""
class SortArrayByParity {
public:
    std::vector<int> sortArrayByParity(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        int k = 0;
        for (int parity = 0; parity < 2; ++parity)
            for (int x : nums)
                if (x % 2 == parity) out[k++] = x;
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const o = []; A.step('First pass: even numbers.', A.arr('nums', a)); for (const p of [0, 1]) a.forEach((x, i) => { if (x % 2 === p) { o.push(x); A.step(`Copy ${x}${p ? ', an odd number' : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('new', o, { hl: { [o.length - 1]: 'ok' } })); } }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Mixed numbers', '[3,1,2,4]', () => run([3, 1, 2, 4]));
""",
        ),
        dict(
            name='Swap even numbers forward',
            idea='Keep the border of the even part; every even number found is swapped to it.',
            approach=r"""
**Partition in place.** `even` is the number of even values placed so far. When the reader finds an even value, swap it with the element at `even` and move the border on.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SortArrayByParity {
public:
    std::vector<int> sortArrayByParity(std::vector<int> nums) {
        int even = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] % 2 != 0) continue;
            int t = nums[i];
            nums[i] = nums[even];
            nums[even++] = t;
        }
        return nums;
    }
};
""",
            trace=r"""
function run(a) {
  a = a.slice(); let e = 0; A.step('The even part is still empty.', A.arr('nums', a), A.vars({ even: 0 })); a.slice().forEach((_, i) => { if (a[i] % 2) { A.step(`${a[i]} is odd: leave it.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ even: e })); return; } const x = a[i]; [a[i], a[e]] = [a[e], a[i]]; e++; A.step(`${x} is even: swap it to position ${e - 1}.`, A.arr('nums', a, { range: [0, e - 1], hl: { [e - 1]: 'ok', ...(i !== e - 1 ? { [i]: 'alt' } : {}) } }), A.vars({ even: e })); }); A.step('Even numbers first, odd ones after.', A.arr('Result', a, { hl: Object.fromEntries(a.map((x, i) => [i, x % 2 ? '' : 'ok'])) }));
}
A.scenario('Mixed numbers', '[3,1,2,4]', () => run([3, 1, 2, 4]));
A.scenario('Even at the start and end', '[2,7,0,9,4]', () => run([2, 7, 0, 9, 4]));
""",
        ),
    ],
)
