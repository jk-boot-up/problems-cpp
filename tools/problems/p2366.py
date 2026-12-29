"""2366. Minimum Replacements to Sort the Array"""

PROBLEM = dict(
    num=2366,
    slug='minimum-replacements-to-sort-the-array',
    title='Minimum Replacements to Sort the Array',
    diff='Hard',
    topic='Greedy',
    spec=r"""
One operation replaces an element by two positive numbers with the same sum. Return the fewest operations after which `nums` is sorted in non-decreasing order.

**Example**
```
[3,9,3]     → 2   (9 becomes 3 + 3 + 3)
[1,2,3,4,5] → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`
""",
    test=r"""
static MinimumReplacements solution;

TEST(examples) {
    expectEqual(2LL, solution.minimumReplacement({3, 9, 3}));
    expectEqual(0LL, solution.minimumReplacement({1, 2, 3, 4, 5}));
    expectEqual(6LL, solution.minimumReplacement({12, 9, 7, 6, 17, 19, 21}));
    expectEqual(99999LL, solution.minimumReplacement({100000, 1}));
}
""",
    versions=[
        dict(
            name='Search the number of parts',
            idea='Raise the number of parts by one until the largest part fits.',
            approach=r"""
**Step by step.** Start with one part and add another as long as the largest one, `⌈x / parts⌉`, is above the limit. Easy to see, but slow for a large number before a small one.

* Time: **O(n · V)** — up to `V` parts per element, `V` being the largest value.
* Space: **O(1)**
""",
            code=r"""
class MinimumReplacements {
public:
    long long minimumReplacement(const std::vector<int>& nums) {
        long long operations = 0;
        int limit = nums.back();
        for (int i = std::ssize(nums) - 2; i >= 0; --i) {
            int parts = 1;
            while (nums[i] > static_cast<long long>(parts) * limit) ++parts;
            operations += parts - 1;
            limit = nums[i] / parts;
        }
        return operations;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let l = a.at(-1), t = 0; A.step(`Start from the right with the limit ${l}.`, A.arr('nums', a, { hl: { [a.length - 1]: 'ok' } })); for (let i = a.length - 2; i >= 0; i--) { let k = 1; for (; a[i] > k * l; k++) A.step(`${a[i]} in ${k} part${k > 1 ? 's' : ''}: the largest is ${Math.ceil(a[i] / k)}, above ${l}.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.vars({ parts: k, limit: l })); t += k - 1; const q = Math.floor(a[i] / k); A.step(`${a[i]} in ${k} part${k > 1 ? 's' : ''}: fits. The smallest part ${q} is the next limit.`, A.arr('nums', a, { hl: { [i]: 'ok' } }), A.vars({ parts: k, operations: t })); l = q; } A.step(`${t} operations.`, A.text('Result', t, 'ok'));
}
A.scenario('Uneven splits', '[8,13,7,5]', () => run([8, 13, 7, 5]));
""",
        ),
        dict(
            name='From the right, split evenly',
            idea='Each number must become parts no larger than what follows; use as few and as even parts as possible.',
            approach=r"""
**Keep the first part large.** The last element stays as it is. Going to the left, `limit` is the largest allowed value. A number `x` needs `⌈x / limit⌉` parts, one operation less than that. Splitting evenly makes the smallest part `⌊x / parts⌋` as large as possible, which is the best limit for the next element.

* Time: **O(n)** — constant work per element.
* Space: **O(1)**
""",
            code=r"""
class MinimumReplacements {
public:
    long long minimumReplacement(const std::vector<int>& nums) {
        long long operations = 0;
        int limit = nums.back();
        for (int i = std::ssize(nums) - 2; i >= 0; --i) {
            int parts = (nums[i] + limit - 1) / limit;
            operations += parts - 1;
            limit = nums[i] / parts;
        }
        return operations;
    }
};
""",
            trace=r"""
function run(a) {
  let l = a.at(-1), t = 0; const P = a.map(x => String(x)); A.step(`The last number ${l} stays. It limits everything before it.`, A.arr('nums', a, { hl: { [a.length - 1]: 'ok' } })); for (let i = a.length - 2; i >= 0; i--) { const k = Math.ceil(a[i] / l), q = Math.floor(a[i] / k), r = a[i] % k; t += k - 1; P[i] = [...Array(k).keys()].map(j => q + (j >= k - r ? 1 : 0)).join('+'); A.step(k === 1 ? `${a[i]} is at most ${l}: keep it.` : `${a[i]} is larger than ${l}: split it into ${k} parts ${P[i]}, ${k - 1} operation${k > 2 ? 's' : ''}.`, A.arr('parts', P, { noIdx: true, hl: { [i]: k === 1 ? 'ok' : 'cur' } }), A.vars({ operations: t, 'next limit': q })); l = q; } A.step(`${t} operations.`, A.text('Result', t, 'ok'));
}
A.scenario('One number to split', '[3,9,3]', () => run([3, 9, 3]));
A.scenario('Uneven splits', '[8,13,7,5]', () => run([8, 13, 7, 5]));
""",
        ),
    ],
)
