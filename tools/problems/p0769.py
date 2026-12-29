"""769. Max Chunks To Make Sorted"""

PROBLEM = dict(
    num=769,
    slug='max-chunks-to-make-sorted',
    title='Max Chunks To Make Sorted',
    diff='Medium',
    topic='Array',
    spec=r"""
`arr` is a permutation of `0 … n - 1`. Divide it into as many chunks as possible so that sorting each chunk separately sorts the whole array. Return their number.

**Example**
```
[4,3,2,1,0] → 1
[1,0,2,3,4] → 4
```

**Constraints**
* `1 <= n <= 10`
""",
    test=r"""
static MaxChunksToSorted solution;

TEST(examples) {
    expectEqual(1, solution.maxChunksToSorted({4, 3, 2, 1, 0}));
    expectEqual(4, solution.maxChunksToSorted({1, 0, 2, 3, 4}));
    expectEqual(2, solution.maxChunksToSorted({2, 0, 1, 4, 3}));
}
""",
    versions=[
        dict(
            name='Monotonic stack of chunk maxima',
            idea='Keep the maximum of each chunk; a smaller value merges chunks.',
            approach=r"""
**General method.** A new value starts its own chunk. If earlier chunks have a larger maximum, the value must move in front of them, so all these chunks are merged into one with the largest maximum. This also works for arbitrary numbers with duplicates.

* Time: **O(n)** — each chunk is pushed and removed once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class MaxChunksToSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        std::stack<int> maxima;
        for (int x : arr) {
            int max = x;
            while (!maxima.empty() && maxima.top() > x) {
                max = std::max(max, maxima.top());
                maxima.pop();
            }
            maxima.push(max);
        }
        return std::ssize(maxima);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const s = []; A.step('The stack holds the maximum of each chunk.', A.arr('arr', a)); a.forEach((x, i) => { let m = x, n = 0; while (s.length && s.at(-1) > x) { m = Math.max(m, s.pop()); n++; } s.push(m); A.step(n ? `${x} is smaller than ${n} chunk maxim${n > 1 ? 'a' : 'um'}: merge into one chunk with maximum ${m}.` : `${x} starts a new chunk.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.stack('chunk maxima', s)); }); A.step(`${s.length} chunks.`, A.text('Result', s.length, 'ok'));
}
A.scenario('Two chunks', '[2,0,1,4,3]', () => run([2, 0, 1, 4, 3]));
""",
        ),
        dict(
            name='Maximum equals index',
            idea='A chunk can end where the largest value so far equals the index.',
            approach=r"""
**All needed values are there.** Up to index `i`, the first `i + 1` values are `0..i` exactly if their maximum is `i`. Then the rest can be handled separately, so a chunk ends here.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaxChunksToSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        int max = 0, chunks = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            max = std::max(max, arr[i]);
            if (max == i) ++chunks;
        }
        return chunks;
    }
};
""",
            trace=r"""
function run(a) {
  let m = 0, c = 0, f = 0; A.step('Watch the largest value so far.', A.arr('arr', a)); a.forEach((x, i) => { m = Math.max(m, x); const e = m === i; if (e) c++; A.step(e ? `The maximum ${m} equals the index: positions ${f} to ${i} form a chunk.` : `The maximum is ${m}, but the index is ${i}: value ${m} belongs further right.`, A.arr('arr', a, { range: [f, i], hl: { [i]: e ? 'ok' : 'cur' } }), A.vars({ max: m, chunks: c })); if (e) f = i + 1; }); A.step(`${c} chunks.`, A.text('Result', c, 'ok'));
}
A.scenario('Four chunks', '[1,0,2,3,4]', () => run([1, 0, 2, 3, 4]));
A.scenario('Two chunks', '[2,0,1,4,3]', () => run([2, 0, 1, 4, 3]));
""",
        ),
    ],
)
