"""1186. Maximum Subarray Sum with One Deletion"""

PROBLEM = dict(
    num=1186,
    slug='maximum-subarray-sum-with-one-deletion',
    title='Maximum Subarray Sum with One Deletion',
    diff='Medium',
    topic="Kadane's Algorithm",
    spec=r"""
Return the largest sum of a non-empty subarray from which at most one element may be deleted; at least one element must remain.

**Example**
```
[1,-2,0,3]    → 4   (delete -2)
[1,-2,-2,3]   → 3
[-1,-1,-1,-1] → -1
```

**Constraints**
* `1 <= arr.length <= 10^5`
""",
    test=r"""
static MaximumSumOneDeletion solution;

TEST(examples) {
    expectEqual(4, solution.maximumSum({1, -2, 0, 3}));
    expectEqual(3, solution.maximumSum({1, -2, -2, 3}));
    expectEqual(-1, solution.maximumSum({-1, -1, -1, -1}));
    expectEqual(-5, solution.maximumSum({-5}));
    expectEqual(12, solution.maximumSum({4, -9, 8, -1}));
}
""",
    versions=[
        dict(
            name='Best sums on both sides',
            idea='Compute the best sum ending before and starting after each element, and join them without it.',
            approach=r"""
**Kadane twice.** `end[i]` is the best sum that ends at `i`, `start[i]` the best that begins at `i`. Deleting `i` gives `end[i - 1] + start[i + 1]`. Without a deletion, the answer is the largest `end[i]`.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
""",
            code=r"""
class MaximumSumOneDeletion {
public:
    int maximumSum(const std::vector<int>& arr) {
        int n = std::ssize(arr), best = arr[0];
        std::vector<int> end = arr;
        std::vector<int> start = arr;
        for (int i = 1; i < n; ++i) {
            end[i] += std::max(0, end[i - 1]);
            best = std::max(best, end[i]);
        }
        for (int i = n - 2; i >= 0; --i) start[i] += std::max(0, start[i + 1]);
        for (int i = 1; i < n - 1; ++i) best = std::max(best, end[i - 1] + start[i + 1]);
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, E = a.slice(), S = a.slice(); for (let i = 1; i < n; i++) E[i] += Math.max(0, E[i - 1]); for (let i = n - 2; i >= 0; i--) S[i] += Math.max(0, S[i + 1]); let b = Math.max(...E); A.step('The numbers.', A.arr('arr', a)); A.step(`Best sums that end here. Without a deletion: ${b}.`, A.arr('arr', a), A.arr('end', E, { hl: { [E.indexOf(b)]: 'ok' } })); A.step('Best sums that start here.', A.arr('arr', a), A.arr('start', S)); for (let i = 1; i < n - 1; i++) { const s = E[i - 1] + S[i + 1]; b = Math.max(b, s); A.step(`Delete ${a[i]}: ${E[i - 1]} + ${S[i + 1] < 0 ? `(${S[i + 1]})` : S[i + 1]} = ${s}.`, A.arr('arr', a, { hl: { [i]: 'bad' } }), A.arr('end', E, { hl: { [i - 1]: 'ok' } }), A.arr('start', S, { hl: { [i + 1]: 'ok' } }), A.vars({ best: b })); } A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Longer example', '[4,-9,8,-1,3,-2]', () => run([4, -9, 8, -1, 3, -2]));
""",
        ),
        dict(
            name='Two running sums',
            idea='Follow the best sum that ends here, once without and once with a deletion.',
            approach=r"""
**Two states.** `full` is the best sum that ends at the current element without a deletion. `cut` is the best with one deletion: either the current element is deleted (the old `full` remains), or an earlier one was (`cut + x`).

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaximumSumOneDeletion {
public:
    int maximumSum(const std::vector<int>& arr) {
        int full = arr[0], cut = arr[0], best = arr[0];
        for (int i = 1; i < std::ssize(arr); ++i) {
            cut = std::max(full, cut + arr[i]);
            full = std::max(full, 0) + arr[i];
            best = std::max(best, std::max(full, cut));
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let f = a[0], c = a[0], b = a[0]; const V = i => [A.arr('arr', a, { hl: { [i]: 'cur' } }), A.vars({ full: f, cut: c, best: b })]; A.step('Begin with the first element.', V(0)); for (let i = 1; i < a.length; i++) { const x = a[i], p = f, q = c + x; c = Math.max(p, q); f = Math.max(f, 0) + x; b = Math.max(b, f, c); A.step(`${x}: without a deletion ${f}. With one: ${p >= q ? `delete ${x} and keep ${p}` : `an earlier one was deleted, ${q}`}.`, V(i)); } A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Delete in the middle', '[1,-2,0,3]', () => run([1, -2, 0, 3]));
A.scenario('Longer example', '[4,-9,8,-1,3,-2]', () => run([4, -9, 8, -1, 3, -2]));
""",
        ),
    ],
)
