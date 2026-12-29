"""565. Array Nesting"""

PROBLEM = dict(
    num=565,
    slug='array-nesting',
    title='Array Nesting',
    diff='Medium',
    topic='Array',
    spec=r"""
`nums` is a permutation of `0..n-1`. Starting at `k`, build `s[k] = {nums[k], nums[nums[k]], …}` until a value repeats. Return the size of
the largest `s[k]`.

**Example**
```
[5,4,0,3,1,6,2] → 4   (0 → 5 → 6 → 2 → 0)
[0,1,2]         → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static ArrayNesting solution;

TEST(examples) {
    expectEqual(4, solution.arrayNesting({5, 4, 0, 3, 1, 6, 2}));
    expectEqual(1, solution.arrayNesting({0, 1, 2}));
    expectEqual(3, solution.arrayNesting({1, 2, 0}));
    expectEqual(2, solution.arrayNesting({1, 0, 3, 2}));
}
""",
    versions=[
        dict(
            name='Walk from every start',
            idea='Follow the numbers from each index until the start is reached again.',
            approach=r"""
**Brute force.** The array is a permutation, so every way returns to its start. All indices of the same circle find the same length.

* Time: **O(n²)** — for one large circle.
* Space: **O(1)**
""",
            code=r"""
class ArrayNesting {
public:
    int arrayNesting(const std::vector<int>& nums) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int length = 1;
            for (int i = nums[start]; i != start; i = nums[i]) ++length;
            best = std::max(best, length);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Each number is the next index.', A.arr('nums', a)); a.forEach((_, s) => { const P = [s]; for (let i = a[s]; i !== s; i = a[i]) P.push(i); const n = P.length > b; b = Math.max(b, P.length); A.step(`From ${s}: ${[...P, s].join('→')}, length ${P.length}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(P.map(i => [i, n ? 'ok' : 'sel'])), [s]: 'cur' } }), A.vars({ best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three circles', '[5,4,0,3,1,6,2]', () => run([5, 4, 0, 3, 1, 6, 2]));
A.scenario('Single numbers', '[0,1,2]', () => run([0, 1, 2]));
""",
        ),
        dict(
            name='Walk each cycle once',
            idea='A permutation splits into cycles; the answer is the longest cycle, and each cycle needs to be walked only once.',
            approach=r"""
**Cycles.** Following `i → nums[i]` in a permutation always returns to the start, and every starting point on the same cycle gives the same
set. Walk each cycle from its first unvisited index, marking indices as visited (by writing `-1`, on a copy), and keep the longest length.

* Time: **O(n)** — every index is visited once.
* Space: **O(n)** — the copy (O(1) if the input may be modified).
""",
            code=r"""
class ArrayNesting {
public:
    int arrayNesting(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        int best = 0;
        for (int i = 0; i < std::ssize(a); ++i) {
            int len = 0;
            for (int j = i; a[j] != -1; ++len) {
                int next = a[j];
                a[j] = -1;
                j = next;
            }
            best = std::max(best, len);
        }
        return best;
    }
};
""",
            trace=r"""
function run(nums) {
  const seen = new Array(nums.length).fill(false), hl = {}; let best = 0, cyc = 0;
  A.step('Follow i → nums[i]. In a permutation this always loops back, so the array splits into cycles.', A.arr('nums', nums));
  for (let i = 0; i < nums.length; i++) {
    if (seen[i]) continue;
    const path = []; let j = i; while (!seen[j]) { seen[j] = true; path.push(j); j = nums[j]; }
    cyc++; const c = cyc % 2 ? 'cur' : 'alt'; path.forEach(p => (hl[p] = c)); best = Math.max(best, path.length);
    A.step(`Cycle from index ${i}: ${path.join(' → ')} → ${i}. Length ${path.length}.`, A.arr('nums', nums, { hl }), A.vars({ longest: best }));
  }
  A.step(`Longest cycle: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Example', '[5,4,0,3,1,6,2]', () => run([5, 4, 0, 3, 1, 6, 2]));
""",
        ),
    ],
)
