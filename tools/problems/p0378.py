"""378. Kth Smallest Element in a Sorted Matrix"""

PROBLEM = dict(
    num=378,
    slug='kth-smallest-element-in-a-sorted-matrix',
    title='Kth Smallest Element in a Sorted Matrix',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
In an `n × n` matrix where every row and every column is sorted ascending, return the `k`-th smallest element (counting duplicates).

**Example**
```
matrix = [[1,5,9],[10,11,13],[12,13,15]], k = 8 → 13
matrix = [[-5]], k = 1 → -5
```

**Constraints**
* `1 <= n <= 300`, `-10^9 <= matrix[i][j] <= 10^9`, `1 <= k <= n²`
""",
    test=r"""
static KthSmallestInMatrix solution;

TEST(examples) {
    expectEqual(13, solution.kthSmallest({{1, 5, 9}, {10, 11, 13}, {12, 13, 15}}, 8));
    expectEqual(-5, solution.kthSmallest({{-5}}, 1));
    expectEqual(1, solution.kthSmallest({{1, 2}, {1, 3}}, 2));
    expectEqual(1, solution.kthSmallest({{1, 5, 9}, {10, 11, 13}, {12, 13, 15}}, 1));
    expectEqual(15, solution.kthSmallest({{1, 5, 9}, {10, 11, 13}, {12, 13, 15}}, 9));
}

TEST(extremes) {
    expectEqual(-1'000'000'000,
                solution.kthSmallest({{-1'000'000'000, 1'000'000'000}, {1'000'000'000, 1'000'000'000}}, 1));
    expectEqual(1'000'000'000,
                solution.kthSmallest({{-1'000'000'000, 1'000'000'000}, {1'000'000'000, 1'000'000'000}}, 2));
}
""",
    versions=[
        dict(
            name='Min-heap over rows',
            idea='Merge the sorted rows with a heap and pop k times.',
            approach=r"""
**k-way merge.** Push the first element of each row. Pop the smallest `k` times; after each pop, push the next element of the same row.
The `k`-th pop is the answer.

* Time: **O(k log n)** — `k` pops from a heap of at most `n` entries.
* Space: **O(n)** — the heap.
""",
            code=r"""
class KthSmallestInMatrix {
public:
    int kthSmallest(const std::vector<std::vector<int>>& matrix, int k) {
        int n = std::ssize(matrix);
        auto larger = [&](const std::vector<int>& a, const std::vector<int>& b) {
            return matrix[a[0]][a[1]] > matrix[b[0]][b[1]];
        };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(larger)> heap(larger);
        for (int r = 0; r < n; ++r) heap.push({r, 0});
        for (int i = 1; i < k; ++i) {
            std::vector<int> cur = heap.top();
            heap.pop();
            if (cur[1] + 1 < n) heap.push({cur[0], cur[1] + 1});
        }
        return matrix[heap.top()[0]][heap.top()[1]];
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(m, k) {
  const n = m.length, heap = m.map((_, r) => [r, 0]), popped = {};
  const view = () => A.stack('heap (value @ row,col)', heap.slice().sort((a, b) => m[a[0]][a[1]] - m[b[0]][b[1]]).map(([r, c]) => `${m[r][c]} @ ${r},${c}`));
  A.step('Each row is sorted. Start the heap with the first element of every row.', A.grid('matrix', m), view());
  let last;
  for (let i = 1; i <= k; i++) {
    heap.sort((a, b) => m[a[0]][a[1]] - m[b[0]][b[1]]); last = heap.shift(); popped[`${last[0]},${last[1]}`] = i === k ? 'ok' : 'dim';
    if (last[1] + 1 < n) heap.push([last[0], last[1] + 1]);
    A.step(`Pop #${i}: ${m[last[0]][last[1]]}. Push the next element of row ${last[0]}.`, A.grid('matrix', m, { hl: popped }), view());
  }
  A.step(`The ${k}th pop is ${m[last[0]][last[1]]}.`, A.text('Result', m[last[0]][last[1]], 'ok'));
}
A.scenario('Example', 'k = 8', () => run([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8));
""",
        ),
        dict(
            name='Binary search on value',
            idea='Binary search on the value; count entries ≤ mid with a staircase walk from the bottom-left corner.',
            approach=r"""
**Search values, not positions.** The answer lies in `[matrix[0][0], matrix[n-1][n-1]]`. For a guess `mid`, count entries `<= mid`:
start at the bottom-left; if the entry is `<= mid`, the whole column above it is too (add `row + 1`, move right), otherwise move up. If
the count is less than `k`, the answer is bigger; otherwise it is `mid` or smaller. The range always ends on a value in the matrix. Use
`long long` so `lo + hi` cannot overflow.

* Time: **O(n log R)** — `R` is the value range; each count is O(n).
* Space: **O(1)**.
""",
            code=r"""
class KthSmallestInMatrix {
public:
    int kthSmallest(const std::vector<std::vector<int>>& matrix, int k) {
        int n = std::ssize(matrix);
        long long lo = matrix[0][0], hi = matrix[n - 1][n - 1];
        while (lo < hi) {
            long long mid = std::midpoint(lo, hi);  // rounds down, also for negative values
            if (countAtMost(matrix, mid) < k) lo = mid + 1;
            else hi = mid;
        }
        return static_cast<int>(lo);
    }

private:
    int countAtMost(const std::vector<std::vector<int>>& m, long long x) {
        int n = std::ssize(m), row = n - 1, col = 0, count = 0;
        while (row >= 0 && col < n) {
            if (m[row][col] <= x) {
                count += row + 1;
                ++col;
            } else {
                --row;
            }
        }
        return count;
    }
};
""",
            trace=r"""
function run(m, k) {
  const n = m.length; let lo = m[0][0], hi = m[n - 1][n - 1];
  A.step(`The ${k}th smallest value lies between ${lo} and ${hi}. Binary search on the value.`, A.grid('matrix', m), A.vars({ k, lo, hi }));
  while (lo < hi) {
    const mid = Math.floor((lo + hi) / 2), hl = {};
    let r = n - 1, c = 0, cnt = 0;
    while (r >= 0 && c < n) { if (m[r][c] <= mid) { for (let i = 0; i <= r; i++) hl[`${i},${c}`] = 'ok'; cnt += r + 1; c++; } else { hl[`${r},${c}`] = 'bad'; r--; } }
    A.step(`mid = ${mid}: the staircase from the bottom-left counts ${cnt} entries ≤ ${mid}. ${cnt < k ? `Fewer than ${k}, so the answer is bigger.` : `At least ${k}, so the answer is ${mid} or smaller.`}`, A.grid('matrix', m, { hl }), A.vars({ lo, hi, mid, count: cnt }));
    if (cnt < k) lo = mid + 1; else hi = mid;
  }
  A.step(`lo = hi = ${lo}: the ${k}th smallest element.`, A.text('Result', lo, 'ok'));
}
A.scenario('Example', 'k = 8', () => run([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8));
""",
        ),
    ],
)
