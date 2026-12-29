"""1470. Shuffle the Array"""

PROBLEM = dict(
    num=1470,
    slug='shuffle-the-array',
    title='Shuffle the Array',
    diff='Easy',
    topic='Array',
    spec=r"""
Given `nums = [x1,…,xn,y1,…,yn]`, return `[x1,y1,x2,y2,…,xn,yn]`.

**Example**
```
nums = [2,5,1,3,4,7], n = 3 → [2,3,5,4,1,7]
```

**Constraints**
* `1 <= n <= 500`
""",
    test=r"""
static ShuffleTheArray solution;

TEST(examples) {
    expectEqual({2, 3, 5, 4, 1, 7}, solution.shuffle({2, 5, 1, 3, 4, 7}, 3));
    expectEqual({1, 4, 2, 3, 3, 2, 4, 1}, solution.shuffle({1, 2, 3, 4, 4, 3, 2, 1}, 4));
    expectEqual({1, 2}, solution.shuffle({1, 2}, 1));
}
""",
    versions=[
        dict(
            name='Interleave halves',
            idea='Element i of the first half and element i of the second half go to positions 2i and 2i + 1.',
            approach=r"""
**Direct placement.** `out[2i] = nums[i]` and `out[2i + 1] = nums[n + i]`.

* Time: **O(n)** — one step per number.
* Space: **O(n)** — the output.
""",
            code=r"""
class ShuffleTheArray {
public:
    std::vector<int> shuffle(const std::vector<int>& nums, int n) {
        std::vector<int> out(2 * n);
        for (int i = 0; i < n; ++i) {
            out[2 * i] = nums[i];
            out[2 * i + 1] = nums[n + i];
        }
        return out;
    }
};
""",
            trace=r"""
function run(nums) {
  const n = nums.length / 2, out = new Array(2 * n).fill('·');
  A.step(`First half x, second half y. Interleave them.`, A.arr('nums', nums, { hl: Object.fromEntries(nums.map((_, i) => [i, i < n ? 'cur' : 'alt'])) }));
  for (let i = 0; i < n; i++) { out[2 * i] = nums[i]; out[2 * i + 1] = nums[n + i]; A.step(`x${i + 1} = ${nums[i]} → position ${2 * i}; y${i + 1} = ${nums[n + i]} → position ${2 * i + 1}.`, A.arr('nums', nums, { hl: { [i]: 'cur', [n + i]: 'alt' } }), A.arr('result', out, { hl: { [2 * i]: 'cur', [2 * i + 1]: 'alt' } })); }
  A.step(`Result: [${out}].`, A.arr('result', out));
}
A.scenario('Example', '[2,5,1,3,4,7]', () => run([2, 5, 1, 3, 4, 7]));
""",
        ),
        dict(
            name='Two numbers in one place',
            idea='Pack each pair into one integer and unpack from the end.',
            approach=r"""
**In place.** The numbers are at most 1000, so they fit into 10 bits. Place `i` of the first half gets the partner in the higher bits. Unpacking from the last pair to the first never overwrites a pair that is still needed.

* Time: **O(n)** — two passes.
* Space: **O(1)** — the array is reused.
""",
            code=r"""
class ShuffleTheArray {
public:
    std::vector<int> shuffle(std::vector<int> nums, int n) {
        for (int i = 0; i < n; ++i) nums[i] |= nums[i + n] << 10;
        for (int i = n - 1; i >= 0; --i) {
            int pair = nums[i];
            nums[2 * i + 1] = pair >> 10;
            nums[2 * i] = pair & 1023;
        }
        return nums;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, n) {
  a = a.slice(); A.step('The partner of i is at i + n.', A.arr('nums', a)); for (let i = 0; i < n; i++) { const x = a[i]; a[i] = `${x}|${a[i + n]}`; A.step(`Pack ${x} and ${a[i + n]} into place ${i}.`, A.arr('nums', a, { hl: { [i]: 'ok', [i + n]: 'sel' } })); } for (let i = n - 1; i >= 0; i--) { const [x, y] = String(a[i]).split('|').map(Number); a[2 * i + 1] = y; a[2 * i] = x; A.step(`Unpack ${x} and ${y} to the places ${2 * i} and ${2 * i + 1}.`, A.arr('nums', a, { hl: { [2 * i]: 'ok', [2 * i + 1]: 'ok' } })); } A.step('Done.', A.arr('Result', a));
}
A.scenario('Three pairs', '[2,5,1,3,4,7]', () => run([2, 5, 1, 3, 4, 7], 3));
A.scenario('One pair', '[1,2]', () => run([1, 2], 1));
""",
        ),
    ],
)
