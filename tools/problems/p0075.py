"""75. Sort Colors"""

PROBLEM = dict(
    num=75,
    slug='sort-colors',
    title='Sort Colors',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
`nums` holds only `0`, `1` and `2` (red, white, blue). Sort it **in place** so equal colours are adjacent in that order, without a
library sort.

**Example**
```
[2,0,2,1,1,0] → [0,0,1,1,2,2]
```

**Constraints**
* `1 <= n <= 300`

**Follow-up:** one pass, constant space.
""",
    test=r"""
static SortColors solution;

TEST(examples) {
    std::vector<int> a = {2, 0, 2, 1, 1, 0};
    solution.sortColors(a);
    expectEqual({0, 0, 1, 1, 2, 2}, a);
    std::vector<int> b = {2, 0, 1};
    solution.sortColors(b);
    expectEqual({0, 1, 2}, b);
}
""",
    versions=[
        dict(
            name='Count the colors',
            idea='Count 0, 1 and 2, then overwrite the array.',
            approach=r"""
**Counting sort.** With only three different values, it is enough to know how often each one occurs. A second pass writes them in order.

* Time: **O(n)** — two passes.
* Space: **O(1)** — three counters.
""",
            code=r"""
class SortColors {
public:
    void sortColors(std::vector<int>& nums) {
        std::vector<int> count(3);
        for (int x : nums) ++count[x];
        int i = 0;
        for (int color = 0; color < 3; ++color)
            while (count[color]-- > 0) nums[i++] = color;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice(); const C = [0, 0, 0]; A.step('Count the colors.', A.arr('nums', a), A.arr('count', C)); a.forEach((x, i) => { C[x]++; A.step(`Color ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('count', C, { hl: { [x]: 'ok' } })); }); let k = 0; C.forEach((c, x) => { const h = {}; for (let j = 0; j < c; j++) { h[k] = 'ok'; a[k++] = x; } A.step(`Write ${c} time${c === 1 ? '' : 's'} ${x}.`, A.arr('nums', a, { hl: h }), A.arr('count', C, { hl: { [x]: 'cur' } })); }); A.step('Sorted.', A.arr('Result', a));
}
A.scenario('Six numbers', '[2,0,2,1,1,0]', () => run([2, 0, 2, 1, 1, 0]));
A.scenario('One color is missing', '[2,0,2,0]', () => run([2, 0, 2, 0]));
""",
        ),
        dict(
            name='Dutch national flag',
            idea='Dutch national flag: three regions (0s, 1s, 2s) grow from both ends in one pass.',
            approach=r"""
**Three pointers.** `lo` is the end of the 0s, `hi` the start of the 2s, `i` the scanner. A 0 swaps to `lo` (both advance), a 2
swaps to `hi` (only `hi` moves, the swapped-in value still needs checking), a 1 just advances `i`.

* Time: **O(n)** — each element is examined at most twice.
* Space: **O(1)** — three indices.
""",
            code=r"""
class SortColors {
public:
    void sortColors(std::vector<int>& nums) {
        int lo = 0, i = 0, hi = std::ssize(nums) - 1;
        while (i <= hi) {
            if (nums[i] == 0) swap(nums, lo++, i++);
            else if (nums[i] == 2) swap(nums, i, hi--);
            else ++i;
        }
    }

private:
    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            trace=r"""
function run(a) {
  let lo = 0, i = 0, hi = a.length - 1;
  const view = (msg, x) => A.step(msg, A.arr('nums', a, { ptr: [[lo, 'lo'], [i, 'i'], [hi, 'hi']], hl: Object.fromEntries(a.map((_, t) => [t, t < lo ? 'bad' : t > hi ? 'sel' : t < i ? 'dim' : t === i ? 'cur' : ''])) }));
  view('Everything left of lo is 0, everything right of hi is 2, and lo..i−1 is 1. i scans the unknown middle.');
  while (i <= hi) {
    if (a[i] === 0) { [a[lo], a[i]] = [a[i], a[lo]]; lo++; i++; view('A 0: swap it into the 0 region and advance lo and i.'); }
    else if (a[i] === 2) { [a[i], a[hi]] = [a[hi], a[i]]; hi--; view('A 2: swap it into the 2 region. Only hi moves, because the swapped-in value is still unchecked.'); }
    else { i++; view('A 1 is already in the right region. Advance i.'); }
  }
  A.step('One pass, and the colours are sorted.', A.arr('nums', a), A.text('Result', JSON.stringify(a), 'ok'));
}
A.scenario('Six colours', 'nums = [2,0,2,1,1,0]', () => run([2, 0, 2, 1, 1, 0]));
""",
        ),
    ],
)
