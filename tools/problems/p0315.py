"""315. Count of Smaller Numbers After Self"""

PROBLEM = dict(
    num=315,
    slug='count-of-smaller-numbers-after-self',
    title='Count of Smaller Numbers After Self',
    diff='Hard',
    topic='Divide and Conquer',
    spec=r"""
For each `nums[i]`, count how many elements to its **right** are strictly smaller. Return the counts.

**Example**
```
[5,2,6,1] → [2,1,1,0]
[-1]      → [0]
[-1,-1]   → [0,0]
```

**Constraints**
* `1 <= nums.length <= 10^5`, `-10^4 <= nums[i] <= 10^4`
""",
    test=r"""
static CountSmaller solution;

TEST(examples) {
    expectEqual({2, 1, 1, 0}, solution.countSmaller({5, 2, 6, 1}));
    expectEqual({0}, solution.countSmaller({-1}));
    expectEqual({0, 0}, solution.countSmaller({-1, -1}));
    expectEqual({2, 0, 0}, solution.countSmaller({2, 0, 1}));
}

TEST(matchesBruteForce) {
    Random rnd(3);
    std::vector<int> a(300);
    for (int i = 0; i < std::ssize(a); ++i) a[i] = rnd.nextInt(41) - 20;
    std::vector<int> got = solution.countSmaller(a);
    for (int i = 0; i < std::ssize(a); ++i) {
        int c = 0;
        for (int j = i + 1; j < std::ssize(a); ++j)
            if (a[j] < a[i]) ++c;
        expectEqual(c, got[i]);
    }
}
""",
    versions=[
        dict(
            name='Brute force',
            idea='For every element, scan everything to its right.',
            approach=r"""
**Double loop.** Count `nums[j] < nums[i]` for each `j > i`.

* Time: **O(n²)** — every pair.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class CountSmaller {
public:
    std::vector<int> countSmaller(const std::vector<int>& nums) {
        std::vector<int> out;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int c = 0;
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[j] < nums[i]) ++c;
            out.push_back(c);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(nums) {
  const out = [];
  A.step('For each element, look at everything to its right.', A.arr('nums', nums));
  nums.forEach((v, i) => {
    const hl = { [i]: 'cur' }; let c = 0;
    for (let j = i + 1; j < nums.length; j++) { if (nums[j] < v) { c++; hl[j] = 'ok'; } else hl[j] = 'dim'; }
    out.push(c);
    A.step(`${v}: ${c} smaller element${c === 1 ? '' : 's'} to the right.`, A.arr('nums', nums, { hl }), A.arr('count', out));
  });
  A.step(`Counts: [${out}].`, A.text('Result', `[${out}]`, 'ok'));
}
A.scenario('Example', '[5,2,6,1]', () => run([5, 2, 6, 1]));
""",
        ),
        dict(
            name='Merge sort counting inversions',
            idea='During merge sort, every right-half element that is placed before a left-half element is smaller and lies after it.',
            approach=r"""
**Merge sort on indices.** Sort an index array by value. When merging two sorted halves, an element taken from the left half has
exactly `j - (mid + 1)` right-half elements already placed before it, and those are smaller (ties go left first, so only strictly
smaller ones count) and originally to its right. Add that to its count.

* Time: **O(n log n)** — merge sort.
* Space: **O(n)** — the index and buffer arrays.
""",
            code=r"""
class CountSmaller {
public:
    std::vector<int> countSmaller(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> idx(n);
        std::vector<int> count(n);
        std::vector<int> buf(n);
        for (int i = 0; i < n; ++i) idx[i] = i;
        sort(nums, idx, buf, count, 0, n - 1);
        std::vector<int> out(count.begin(), count.end());
        return out;
    }

private:
    void sort(const std::vector<int>& nums, std::vector<int>& idx, std::vector<int>& buf, std::vector<int>& count,
              int lo, int hi) {
        if (lo >= hi) return;
        int mid = std::midpoint(lo, hi);
        sort(nums, idx, buf, count, lo, mid);
        sort(nums, idx, buf, count, mid + 1, hi);
        int i = lo, j = mid + 1, k = lo;
        while (i <= mid || j <= hi) {
            if (j > hi || (i <= mid && nums[idx[i]] <= nums[idx[j]])) {
                count[idx[i]] += j - (mid + 1);
                buf[k++] = idx[i++];
            } else {
                buf[k++] = idx[j++];
            }
        }
        std::copy_n(buf.begin() + lo, hi - lo + 1, idx.begin() + lo);
    }
};
""",
            trace=r"""
function run(nums) {
  const n = nums.length, count = new Array(n).fill(0); let idx = nums.map((_, i) => i);
  A.step('Merge sort the positions by value. Count, for each element, the smaller right-half elements that overtake it.', A.arr('nums', nums), A.arr('count', count));
  (function sort(lo, hi) {
    if (lo >= hi) return;
    const mid = (lo + hi) >> 1; sort(lo, mid); sort(mid + 1, hi);
    const buf = []; let i = lo, j = mid + 1; const notes = [];
    while (i <= mid || j <= hi) {
      if (j > hi || (i <= mid && nums[idx[i]] <= nums[idx[j]])) { const c = j - (mid + 1); if (c) notes.push(`${nums[idx[i]]} +${c}`); count[idx[i]] += c; buf.push(idx[i++]); }
      else buf.push(idx[j++]);
    }
    const left = idx.slice(lo, mid + 1).map(k => nums[k]), right = idx.slice(mid + 1, hi + 1).map(k => nums[k]);
    for (let k = lo; k <= hi; k++) idx[k] = buf[k - lo];
    A.step(`Merge [${left}] with [${right}]. ${notes.length ? `Smaller ones overtook: ${notes.join(', ')}.` : 'No left element is overtaken.'}`, A.arr('sorted by value', idx.map(k => nums[k]), { range: [lo, hi] }), A.arr('count', count, { hl: Object.fromEntries(buf.map(k => [k, 'cur'])) }));
  })(0, n - 1);
  A.step(`Counts: [${count}].`, A.arr('nums', nums), A.arr('count', count, { hl: Object.fromEntries(count.map((_, i) => [i, 'ok'])) }));
}
A.scenario('Example', '[5,2,6,1]', () => run([5, 2, 6, 1]));
A.scenario('With ties', '[3,1,3,2,1]', () => run([3, 1, 3, 2, 1]));
""",
        ),
    ],
)
