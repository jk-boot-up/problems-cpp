"""768. Max Chunks To Make Sorted II"""

PROBLEM = dict(
    num=768,
    slug='max-chunks-to-make-sorted-ii',
    title='Max Chunks To Make Sorted II',
    diff='Hard',
    topic='Monotonic Stack',
    spec=r"""
Split `arr` into as many chunks as possible so that sorting each chunk separately gives the sorted array. Return the number of chunks.

**Example**
```
[5,4,3,2,1] → 1
[2,1,3,4,4] → 4
```

**Constraints**
* `1 <= arr.length <= 2000`
""",
    test=r"""
static MaxChunksSorted solution;

TEST(examples) {
    expectEqual(1, solution.maxChunksToSorted({5, 4, 3, 2, 1}));
    expectEqual(4, solution.maxChunksToSorted({2, 1, 3, 4, 4}));
    expectEqual(1, solution.maxChunksToSorted({7}));
    expectEqual(3, solution.maxChunksToSorted({1, 4, 2, 3, 6, 5}));
}
""",
    versions=[
        dict(
            name='Compare with the sorted array',
            idea='A chunk can end where the prefix has the same sum as the sorted prefix.',
            approach=r"""
**Prefix sums.** The sorted prefix has the smallest possible sum for its length. Equal sums therefore mean equal numbers in both prefixes.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class MaxChunksSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        std::vector<int> sorted = arr;
        std::sort(sorted.begin(), sorted.end());
        int chunks = 0;
        long long difference = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            difference += arr[i] - sorted[i];
            if (difference == 0) ++chunks;
        }
        return chunks;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y); let p = 0, q = 0, c = 0, f = 0; A.step('Compare the prefix sums with those of the sorted array.', A.arr('arr', a), A.arr('sorted', s)); a.forEach((x, i) => { p += x; q += s[i]; const o = p === q; if (o) c++; A.step(`Sums ${p} and ${q}${o ? ': a chunk ends here' : ''}.`, A.arr('arr', a, { range: [f, i], hl: { [i]: o ? 'ok' : 'cur' } }), A.arr('sorted', s, { range: [f, i], hl: { [i]: o ? 'ok' : 'cur' } }), A.vars({ chunks: c })); if (o) f = i + 1; }); A.step(`${c} chunk${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Chunks are joined', '[1,4,2,3,6,5]', () => run([1, 4, 2, 3, 6, 5]));
""",
        ),
        dict(
            name='Maximum on the left, minimum on the right',
            idea='A cut is possible where nothing on the left is larger than anything on the right.',
            approach=r"""
**Two directions.** Compute the smallest number from each index to the end. While reading from the left, keep the maximum; if it is at most the minimum of the rest, cut here.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the minima.
""",
            code=r"""
class MaxChunksSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        int n = std::ssize(arr), chunks = 1;
        std::vector<int> min = arr;
        for (int i = n - 2; i >= 0; --i) min[i] = std::min(min[i], min[i + 1]);
        for (int i = 0, max = 0; i < n - 1; ++i) {
            max = std::max(max, arr[i]);
            if (max <= min[i + 1]) ++chunks;
        }
        return chunks;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, m = a.slice(); for (let i = n - 2; i >= 0; i--) m[i] = Math.min(m[i], m[i + 1]); let M = 0, c = 1; A.step('Smallest number from each index to the end.', A.arr('arr', a), A.arr('minimum from here', m)); for (let i = 0; i < n - 1; i++) { M = Math.max(M, a[i]); const o = M <= m[i + 1]; if (o) c++; A.step(`Up to ${i}: maximum ${M}. The rest begins with minimum ${m[i + 1]}: ${o ? 'cut' : 'no cut'}.`, A.arr('arr', a, { range: [0, i] }), A.arr('minimum from here', m, { hl: { [i + 1]: o ? 'ok' : 'bad' } }), A.vars({ chunks: c })); } A.step(`${c} chunk${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Chunks are joined', '[1,4,2,3,6,5]', () => run([1, 4, 2, 3, 6, 5]));
""",
        ),
        dict(
            name='Stack of chunk maxima',
            idea='A smaller number merges all chunks whose maximum is larger.',
            approach=r"""
**Maximum per chunk.** The stack holds the maxima of the chunks so far, in rising order. A number that is at least as large as the top starts its own chunk. A smaller one must come before all larger numbers, so every chunk with a larger maximum is joined; the joined chunk keeps the largest maximum.

* Time: **O(n)** — each element is pushed and popped at most once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class MaxChunksSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        std::stack<int> maxima;
        for (int x : arr) {
            int max = maxima.empty() ? x : std::max(x, maxima.top());
            while (!maxima.empty() && maxima.top() > x) maxima.pop();
            maxima.push(max);
        }
        return std::ssize(maxima);
    }
};
""",
            trace=r"""
function run(a) {
  const S = []; A.step('Each stack entry is the maximum of a chunk.', A.arr('arr', a), A.stack('maxima', S)); a.forEach((x, i) => { const t = S.at(-1), m = S.length ? Math.max(x, t) : x; let k = 0; while (S.length && S.at(-1) > x) { S.pop(); k++; } S.push(m); A.step(k ? `${x} is smaller than ${k} maxim${k > 1 ? 'a: join these chunks' : 'um: it joins that chunk'}, the maximum is ${m}.` : `${x} starts its own chunk.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.stack('maxima', S)); }); A.step(`${S.length} chunk${S.length === 1 ? '' : 's'}.`, A.text('Result', S.length, 'ok'));
}
A.scenario('Chunks are joined', '[1,4,2,3,6,5]', () => run([1, 4, 2, 3, 6, 5]));
A.scenario('Equal numbers', '[2,1,3,4,4]', () => run([2, 1, 3, 4, 4]));
""",
        ),
    ],
)
