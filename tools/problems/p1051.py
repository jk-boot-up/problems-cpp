"""1051. Height Checker"""

PROBLEM = dict(
    num=1051,
    slug='height-checker',
    title='Height Checker',
    diff='Easy',
    topic='Sorting',
    spec=r"""
Return the number of positions where `heights` differs from its sorted order.

**Example**
```
[1,1,4,2,1,3] → 3
[5,1,2,3,4]   → 5
[1,2,3,4,5]   → 0
```

**Constraints**
* `1 <= heights.length, heights[i] <= 100`
""",
    test=r"""
static HeightChecker solution;

TEST(examples) {
    expectEqual(3, solution.heightChecker({1, 1, 4, 2, 1, 3}));
    expectEqual(5, solution.heightChecker({5, 1, 2, 3, 4}));
    expectEqual(0, solution.heightChecker({1, 2, 3, 4, 5}));
}
""",
    versions=[
        dict(
            name='Sort a copy',
            idea='Compare the array with its sorted copy.',
            approach=r"""
**Direct solution.** Works for any heights.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
""",
            code=r"""
class HeightChecker {
public:
    int heightChecker(const std::vector<int>& heights) {
        std::vector<int> expected = heights;
        std::sort(expected.begin(), expected.end());
        int wrong = 0;
        for (int i = 0; i < std::ssize(heights); ++i)
            if (heights[i] != expected[i]) ++wrong;
        return wrong;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y); let w = 0; const hl = {}; A.step('Sort a copy.', A.arr('heights', a), A.arr('expected', s)); a.forEach((x, i) => { const b = x !== s[i]; if (b) w++; hl[i] = b ? 'bad' : 'ok'; A.step(`Position ${i}: ${x} and ${s[i]} ${b ? 'differ' : 'are equal'}.`, A.arr('heights', a, { hl }), A.arr('expected', s, { hl }), A.vars({ wrong: w })); }); A.step(`${w} wrong positions.`, A.text('Result', w, 'ok'));
}
A.scenario('Some in place', '[1,1,4,2,1,3]', () => run([1, 1, 4, 2, 1, 3]));
""",
        ),
        dict(
            name='Counting sort',
            idea='Heights go only up to 100, so counters produce the expected order while comparing.',
            approach=r"""
**Walk through the counters.** Count each height. `h` is the smallest height that still has a count; it is the expected value for the next position. Compare and use up one count.

* Time: **O(n + 100)** — one pass plus the counters.
* Space: **O(1)** — 101 counters.
""",
            code=r"""
class HeightChecker {
public:
    int heightChecker(const std::vector<int>& heights) {
        std::vector<int> count(101);
        for (int h : heights) ++count[h];
        int wrong = 0, expected = 0;
        for (int h : heights) {
            while (count[expected] == 0) ++expected;
            if (h != expected) ++wrong;
            --count[expected];
        }
        return wrong;
    }
};
""",
            trace=r"""
function run(a) {
  const c = new Array(Math.max(...a) + 1).fill(0); a.forEach(x => c[x]++); let w = 0, e = 0; const hl = {}; A.step('Count each height.', A.arr('heights', a), A.arr('count', c)); a.forEach((x, i) => { while (!c[e]) e++; const b = x !== e; if (b) w++; c[e]--; hl[i] = b ? 'bad' : 'ok'; A.step(`Position ${i}: expected ${e}, found ${x}${b ? ', wrong' : ''}.`, A.arr('heights', a, { hl }), A.arr('count', c, { hl: { [e]: 'cur' } }), A.vars({ wrong: w })); }); A.step(`${w} wrong positions.`, A.text('Result', w, 'ok'));
}
A.scenario('Some in place', '[1,1,4,2,1,3]', () => run([1, 1, 4, 2, 1, 3]));
A.scenario('All shifted', '[5,1,2,3,4]', () => run([5, 1, 2, 3, 4]));
""",
        ),
    ],
)
