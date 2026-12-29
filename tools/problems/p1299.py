"""1299. Replace Elements with Greatest Element on Right Side"""

PROBLEM = dict(
    num=1299,
    slug='replace-elements-with-greatest-element-on-right-side',
    title='Replace Elements with Greatest Element on Right Side',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Replace every element with the greatest element to its right, and the last element with `-1`.

**Example**
```
[17,18,5,4,6,1] → [18,6,6,6,1,-1],   [400] → [-1]
```

**Constraints**
* `1 <= arr.length <= 10^4`
""",
    test=r"""
static ReplaceWithGreatestOnRight solution;

TEST(examples) {
    expectEqual({18, 6, 6, 6, 1, -1}, solution.replaceElements({17, 18, 5, 4, 6, 1}));
    expectEqual({-1}, solution.replaceElements({400}));
}
""",
    versions=[
        dict(
            name='Search the maximum each time',
            idea='Go through all numbers on the right for every place.',
            approach=r"""
**Brute force.** The old value of a place is not needed by the places behind it, so the array can be changed from left to right.

* Time: **O(n²)** — a search for each place.
* Space: **O(1)** — in place.
""",
            code=r"""
class ReplaceWithGreatestOnRight {
public:
    std::vector<int> replaceElements(std::vector<int> arr) {
        for (int i = 0; i < std::ssize(arr); ++i) {
            int best = -1;
            for (int j = i + 1; j < std::ssize(arr); ++j) best = std::max(best, arr[j]);
            arr[i] = best;
        }
        return arr;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice(); A.step('Search the largest number behind each place.', A.arr('arr', a)); for (let i = 0; i < a.length; i++) { const r = a.slice(i + 1), m = Math.max(-1, ...r), j = r.length ? i + 1 + r.indexOf(m) : -1, o = a[i]; a[i] = m; A.step(j < 0 ? `Nothing stands behind ${o}: -1.` : `${o} becomes ${m}.`, A.arr('arr', a, { ...(j < 0 ? {} : { range: [i + 1, a.length - 1] }), hl: { [i]: 'ok', ...(j < 0 ? {} : { [j]: 'cur' }) } })); } A.step('Done.', A.arr('Result', a));
}
A.scenario('Six numbers', '[17,18,5,4,6,1]', () => run([17, 18, 5, 4, 6, 1]));
A.scenario('One number', '[400]', () => run([400]));
""",
        ),
        dict(
            name='Right-to-left running maximum',
            idea='Walk from the right, carrying the maximum seen so far.',
            approach=r"""
**Suffix maximum.** Start with `max = -1`; going right to left, store `max` in the slot, then update `max` with the old value.

* Time: **O(n)** — one pass.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class ReplaceWithGreatestOnRight {
public:
    std::vector<int> replaceElements(const std::vector<int>& arr) {
        std::vector<int> out(arr.size());
        int max = -1;
        for (int i = std::ssize(arr) - 1; i >= 0; --i) {
            out[i] = max;
            max = std::max(max, arr[i]);
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const out = new Array(a.length).fill(''); let max = -1;
  for (let i = a.length - 1; i >= 0; i--) { out[i] = max; A.step(`Index ${i}: the greatest value to its right is ${max}. Then the running maximum becomes ${Math.max(max, a[i])}.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('result', out, { hl: { [i]: 'ok' } })); max = Math.max(max, a[i]); }
}
A.scenario('Classic', 'arr = [17,18,5,4,6,1]', () => run([17, 18, 5, 4, 6, 1]));
""",
        ),
    ],
)
