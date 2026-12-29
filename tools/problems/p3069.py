"""3069. Distribute Elements Into Two Arrays I"""

PROBLEM = dict(
    num=3069,
    slug='distribute-elements-into-two-arrays-i',
    title='Distribute Elements Into Two Arrays I',
    diff='Easy',
    topic='Simulation',
    spec=r"""
The first number goes to `arr1`, the second to `arr2`. Every further number goes to `arr1` if the last element of `arr1` is larger than that of `arr2`, otherwise to `arr2`. Return `arr1` followed by `arr2`.

**Example**
```
[2,1,3]   → [2,3,1]
[5,4,3,8] → [5,3,4,8]
```

**Constraints**
* `3 <= nums.length <= 50`, all numbers differ
""",
    test=r"""
static DistributeElements solution;

TEST(examples) {
    expectEqual({2, 3, 1}, solution.resultArray({2, 1, 3}));
    expectEqual({5, 3, 4, 8}, solution.resultArray({5, 4, 3, 8}));
    expectEqual({1, 2, 3, 4}, solution.resultArray({1, 2, 3, 4}));
}
""",
    versions=[
        dict(
            name='One array from both ends',
            idea='Write arr1 from the left and arr2 from the right, then turn the right part around.',
            approach=r"""
**Only the result array.** The last elements are next to the free gap in the middle. In the end, the second part is in reverse order.

* Time: **O(n)** — one pass and one reversal.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class DistributeElements {
public:
    std::vector<int> resultArray(const std::vector<int>& nums) {
        int n = std::ssize(nums), left = 0, right = n - 1;
        std::vector<int> out(n);
        out[left] = nums[0];
        out[right] = nums[1];
        for (int i = 2; i < n; ++i) {
            if (out[left] > out[right]) out[++left] = nums[i];
            else out[--right] = nums[i];
        }
        for (int i = right, j = n - 1; i < j; ++i, --j) {
            std::swap(out[i], out[j]);
        }
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const m = n.length, o = new Array(m).fill(''); let l = 0, r = m - 1; o[l] = n[0]; o[r] = n[1]; const V = h => A.arr('out', o, { hl: { ...Object.fromEntries(o.map((_, i) => [i, i <= l ? 'ok' : i >= r ? 'alt' : ''])), ...h } }); A.step('arr1 grows from the left, arr2 from the right.', A.arr('nums', n), V()); for (let i = 2; i < m; i++) { const w = o[l] > o[r], x = o[l], y = o[r]; if (w) o[++l] = n[i]; else o[--r] = n[i]; A.step(`${x} ${w ? '>' : '<'} ${y}: ${n[i]} goes to the ${w ? 'left' : 'right'}.`, A.arr('nums', n, { hl: { [i]: 'cur' } }), V({ [w ? l : r]: 'cur' })); } const t = o.splice(r).reverse(); o.push(...t); A.step('Reverse the right part.', V()); A.step('Done.', A.arr('Result', o));
}
A.scenario('Five numbers', '[5,4,3,8,1]', () => run([5, 4, 3, 8, 1]));
""",
        ),
        dict(
            name='Two lists',
            idea='Append each number to the list with the larger last element.',
            approach=r"""
**Follow the rules.** Two lists and one comparison per number.

* Time: **O(n)** — one pass and joining the lists.
* Space: **O(n)** — the lists.
""",
            code=r"""
class DistributeElements {
public:
    std::vector<int> resultArray(const std::vector<int>& nums) {
        std::vector<int> a = {nums[0]};
        std::vector<int> b = {nums[1]};
        for (int i = 2; i < std::ssize(nums); ++i) (a.back() > b.back() ? a : b).push_back(nums[i]);
        a.insert(a.end(), b.begin(), b.end());
        return a;
    }
};
""",
            trace=r"""
function run(n) {
  const a = [n[0]], b = [n[1]]; A.step('The first two numbers are given.', A.arr('nums', n, { hl: { 0: 'ok', 1: 'alt' } }), A.arr('arr1', a), A.arr('arr2', b)); for (let i = 2; i < n.length; i++) { const x = a.at(-1), y = b.at(-1), o = x > y; A.step(`Last elements: ${x} ${o ? '>' : '<'} ${y}.`, A.arr('nums', n, { hl: { [i]: 'cur' } }), A.arr('arr1', a, { hl: { [a.length - 1]: o ? 'ok' : '' } }), A.arr('arr2', b, { hl: { [b.length - 1]: o ? '' : 'alt' } })); (o ? a : b).push(n[i]); A.step(`${n[i]} goes to ${o ? 'arr1' : 'arr2'}.`, A.arr('arr1', a, { hl: o ? { [a.length - 1]: 'ok' } : {} }), A.arr('arr2', b, { hl: o ? {} : { [b.length - 1]: 'alt' } })); } A.step('Join both.', A.arr('Result', [...a, ...b]));
}
A.scenario('Five numbers', '[5,4,3,8,1]', () => run([5, 4, 3, 8, 1]));
A.scenario('Rising numbers', '[1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
    ],
)
