"""1608. Special Array With X Elements Greater Than or Equal X"""

PROBLEM = dict(
    num=1608,
    slug='special-array-with-x-elements-greater-than-or-equal-x',
    title='Special Array With X Elements Greater Than or Equal X',
    diff='Easy',
    topic='Counting',
    spec=r"""
Return the number `x` for which exactly `x` numbers of the array are greater than or equal to `x`, or `-1`. There is at most one such `x`.

**Example**
```
[3,5]       → 2
[0,0]       → -1
[0,4,3,0,4] → 3
```

**Constraints**
* `1 <= n <= 100`, values up to `1000`
""",
    test=r"""
static SpecialArray solution;

TEST(examples) {
    expectEqual(2, solution.specialArray({3, 5}));
    expectEqual(-1, solution.specialArray({0, 0}));
    expectEqual(3, solution.specialArray({0, 4, 3, 0, 4}));
    expectEqual(-1, solution.specialArray({3, 6, 7, 7, 0}));
}
""",
    versions=[
        dict(
            name='Try each x',
            idea='Count the sufficiently large numbers for every candidate.',
            approach=r"""
**Brute force.** Test all `x` from 1 to `n`.

* Time: **O(n²)** — one pass per candidate.
* Space: **O(1)**
""",
            code=r"""
class SpecialArray {
public:
    int specialArray(const std::vector<int>& nums) {
        for (int x = 1; x <= std::ssize(nums); ++x) {
            int atLeast = 0;
            for (int v : nums)
                if (v >= x) ++atLeast;
            if (atLeast == x) return x;
        }
        return -1;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Test each x from 1 on.', A.arr('nums', a)); for (let x = 1; x <= a.length; x++) { const t = a.filter(v => v >= x).length, o = t === x; A.step(`x = ${x}: ${t} number${t === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((v, i) => [i, v >= x ? (o ? 'ok' : 'cur') : ''])) }), A.vars({ x, atLeast: t })); if (o) { A.step(`${x}.`, A.text('Result', x, 'ok')); return; } } A.step('Not special.', A.text('Result', -1, 'bad'));
}
A.scenario('Special', '[0,4,3,0,4]', () => run([0, 4, 3, 0, 4]));
A.scenario('Not special', '[3,6,7,7,0]', () => run([3, 6, 7, 7, 0]));
""",
        ),
        dict(
            name='Sort and compare',
            idea='In the sorted array, the number of large values can be read off the index.',
            approach=r"""
**Gap between two neighbours.** After sorting, `n - i` numbers begin at index `i`. For `x = n - i`, all of them must be at least `x`, and the number before index `i` must be smaller than `x`.

* Time: **O(n log n)** — sorting, then one pass.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class SpecialArray {
public:
    int specialArray(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        for (int i = 0; i < std::ssize(sorted); ++i) {
            int x = std::ssize(sorted) - i;
            if (sorted[i] >= x && (i == 0 || sorted[i - 1] < x)) return x;
        }
        return -1;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), n = s.length; A.step('The numbers.', A.arr('nums', a)); A.step('Sort them.', A.arr('sorted', s)); for (let i = 0; i < n; i++) { const x = n - i, p = s[i] >= x, q = i === 0 || s[i - 1] < x; A.step(`x = ${x}: ${s[i]} ${p ? 'is large enough' : 'is too small'}${p ? (q ? ', and the one before is smaller' : ', but the one before as well') : ''}.`, A.arr('sorted', s, { range: [i, n - 1], hl: { [i]: p ? 'ok' : 'bad', [i - 1]: q ? 'sel' : 'bad' } })); if (p && q) { A.step(`${x}.`, A.text('Result', x, 'ok')); return; } } A.step('Not special.', A.text('Result', -1, 'bad'));
}
A.scenario('Special', '[0,4,3,0,4]', () => run([0, 4, 3, 0, 4]));
A.scenario('Not special', '[3,6,7,7,0]', () => run([3, 6, 7, 7, 0]));
""",
        ),
        dict(
            name='Count from the right',
            idea='x can be at most n, so count the numbers by value and add up from the top.',
            approach=r"""
**Buckets.** Numbers above `n` can be counted as `n`, because `x` is never larger than `n`. Going down from `x = n`, `atLeast` grows by the numbers with exactly this value. If it equals `x`, the answer is found.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the buckets.
""",
            code=r"""
class SpecialArray {
public:
    int specialArray(const std::vector<int>& nums) {
        int n = std::ssize(nums), atLeast = 0;
        std::vector<int> count(n + 1);
        for (int v : nums) ++count[std::min(v, n)];
        for (int x = n; x > 0; --x) {
            atLeast += count[x];
            if (atLeast == x) return x;
        }
        return -1;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, C = new Array(n + 1).fill(0); let t = 0; a.forEach(v => C[Math.min(v, n)]++); A.step(`Values above ${n} count as ${n}.`, A.arr('nums', a), A.arr('count', C)); for (let x = n; x > 0; x--) { t += C[x]; const o = t === x; A.step(`x = ${x}: ${t} number${t === 1 ? ' is' : 's are'} at least ${x}${o ? '. This fits' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((v, i) => [i, v >= x ? (o ? 'ok' : 'cur') : ''])) }), A.arr('count', C, { range: [x, n] }), A.vars({ atLeast: t })); if (o) { A.step(`${x}.`, A.text('Result', x, 'ok')); return; } } A.step('No x fits.', A.arr('count', C)); A.step('Not special.', A.text('Result', -1, 'bad'));
}
A.scenario('Special', '[0,4,3,0,4]', () => run([0, 4, 3, 0, 4]));
A.scenario('Not special', '[3,6,7,7,0]', () => run([3, 6, 7, 7, 0]));
""",
        ),
    ],
)
