"""274. H-Index"""

PROBLEM = dict(
    num=274,
    slug='h-index',
    title='H-Index',
    diff='Medium',
    topic='Array / String',
    spec=r"""
`citations[i]` is the number of citations of a researcher's `i`-th paper. Return the researcher's **h-index**: the largest
`h` such that at least `h` papers each have at least `h` citations.

**Example 1**
```
Input:  citations = [3,0,6,1,5]
Output: 3   (three papers have ≥ 3 citations)
```

**Example 2**
```
Input:  citations = [1,3,1]
Output: 1
```

**Constraints**
* `1 <= n <= 5000`
* `0 <= citations[i] <= 1000`
""",
    test=r"""
static HIndex solution;

TEST(example1) { expectEqual(3, solution.hIndex({3, 0, 6, 1, 5})); }

TEST(example2) { expectEqual(1, solution.hIndex({1, 3, 1})); }

TEST(noCitations) { expectEqual(0, solution.hIndex({0, 0})); }

TEST(allHighlyCited) { expectEqual(3, solution.hIndex({100, 100, 100})); }
""",
    versions=[
        dict(
            name='Sort descending',
            idea='Sort citations high to low; h grows while the (h+1)-th paper still has more than h citations.',
            approach=r"""
**Sort.** Sort ascending and scan from the top: the paper at rank `h + 1` (counting from the most cited) must have at least
`h + 1` citations for the h-index to reach `h + 1`.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — the sort's recursion stack.
""",
            code=r"""
class HIndex {
public:
    int hIndex(const std::vector<int>& citations) {
        std::vector<int> c = citations;
        std::sort(c.begin(), c.end());
        int n = std::ssize(c), h = 0;
        while (h < n && c[n - 1 - h] > h) {
            ++h;
        }
        return h;
    }
};
""",
            tc='nlogn',
            sc='log',
            trace=r"""
function run(c) {
  const s = c.slice().sort((x, y) => y - x);
  let h = 0;
  A.step('Sort the citations from most to least cited.', A.arr('citations', c), A.arr('sorted (desc)', s));
  while (h < s.length && s[h] > h) { A.step(`Paper #${h + 1} has ${s[h]} citations, at least ${h + 1}. So h can be ${h + 1}.`, A.arr('sorted (desc)', s, { hl: s.map((_, t) => [t, t <= h ? 'ok' : '']) }), A.vars({ h: h + 1 })); h++; }
  A.step(h < s.length ? `Paper #${h + 1} has only ${s[h]} citations, fewer than ${h + 1}. Stop: the h-index is ${h}.` : `Every paper qualifies, so the h-index is ${h}.`, A.arr('sorted (desc)', s, { hl: s.map((_, t) => [t, t < h ? 'ok' : 'bad']) }), A.text('Result', h, 'ok'));
}
A.scenario('Mixed citations', 'citations = [3,0,6,1,5]', () => run([3, 0, 6, 1, 5]));
""",
        ),
        dict(
            name='Counting buckets',
            idea='Count papers by citation (capped at n), then walk down from n until at least h papers have h or more citations.',
            approach=r"""
**Counting sort.** The answer is at most `n`, so put every paper into a bucket `min(c, n)`. Walk `h` from `n` down to 0,
keeping a running total of papers with at least `h` citations. The first `h` where that total reaches `h` is the answer.

* Time: **O(n)** — one pass to fill buckets, one pass down them.
* Space: **O(n)** — the bucket array of size n + 1.
""",
            code=r"""
class HIndex {
public:
    int hIndex(const std::vector<int>& citations) {
        int n = std::ssize(citations);
        std::vector<int> buckets(n + 1);
        for (int c : citations) {
            ++buckets[std::min(c, n)];
        }
        int papers = 0;
        for (int h = n; h >= 0; --h) {
            papers += buckets[h];
            if (papers >= h) {
                return h;
            }
        }
        return 0;
    }
};
""",
            trace=r"""
function run(c) {
  const n = c.length, b = new Array(n + 1).fill(0);
  A.step(`The h-index can be at most ${n}, the number of papers. Make buckets 0 to ${n}; a paper with more than ${n} citations goes in bucket ${n}.`, A.arr('citations', c), A.arr('buckets', b));
  c.forEach((x, i) => { b[Math.min(x, n)]++; A.step(`Paper ${i} has ${x} citations, so it goes in bucket ${Math.min(x, n)}.`, A.arr('citations', c, { hl: { [i]: 'cur' } }), A.arr('buckets', b, { hl: { [Math.min(x, n)]: 'sel' } })); });
  let papers = 0;
  for (let h = n; h >= 0; h--) {
    papers += b[h];
    const ok = papers >= h;
    A.step(`h = ${h}: ${papers} paper${papers === 1 ? '' : 's'} have at least ${h} citations. ${ok ? `That is enough, so the h-index is ${h}.` : `We need ${h}, so try a smaller h.`}`, A.arr('buckets', b, { ptr: [[h, 'h']], hl: b.map((_, t) => [t, t >= h ? (ok ? 'ok' : 'sel') : 'dim']) }), A.vars({ h, papers }));
    if (ok) { A.step(`The answer is ${h}.`, A.arr('citations', c, { hl: c.map((x, t) => [t, x >= h ? 'ok' : 'dim']) }), A.text('Result', h, 'ok')); return; }
  }
}
A.scenario('Mixed citations', 'citations = [3,0,6,1,5]', () => run([3, 0, 6, 1, 5]));
A.scenario('Small counts', 'citations = [1,3,1]', () => run([1, 3, 1]));
A.scenario('Edge: no citations', 'citations = [0,0]', () => run([0, 0]));
""",
        ),
    ],
)
