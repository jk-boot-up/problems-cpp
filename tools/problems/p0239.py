"""239. Sliding Window Maximum"""

PROBLEM = dict(
    num=239,
    slug='sliding-window-maximum',
    title='Sliding Window Maximum',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
A window of size `k` slides over `nums` from left to right. Return the maximum of each window position.

**Example**
```
nums = [1,3,-1,-3,5,3,6,7], k = 3 → [3,3,5,5,6,7]
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`
""",
    test=r"""
static SlidingWindowMaximum solution;

TEST(example) { expectEqual({3, 3, 5, 5, 6, 7}, solution.maxSlidingWindow({1, 3, -1, -3, 5, 3, 6, 7}, 3)); }

TEST(kOne) { expectEqual({1}, solution.maxSlidingWindow({1}, 1)); }

TEST(decreasing) { expectEqual({5, 4, 3}, solution.maxSlidingWindow({5, 4, 3, 2, 1}, 3)); }
""",
    versions=[
        dict(
            name='Search every window',
            idea='Look through all k numbers of each window.',
            approach=r"""
**Brute force.** Every window is searched from the beginning, although neighbouring windows share almost all numbers.

* Time: **O(n · k)** — `k` numbers for each window.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class SlidingWindowMaximum {
public:
    std::vector<int> maxSlidingWindow(const std::vector<int>& nums, int k) {
        std::vector<int> out(std::ssize(nums) - k + 1);
        for (int start = 0; start < std::ssize(out); ++start) {
            out[start] = nums[start];
            for (int i = start + 1; i < start + k; ++i) out[start] = std::max(out[start], nums[i]);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  const R = []; A.step(`Windows of length ${k}.`, A.arr('nums', a)); for (let s = 0; s + k <= a.length; s++) { const w = a.slice(s, s + k), m = Math.max(...w); R.push(m); A.step(`Maximum of ${w.join(', ')}: ${m}.`, A.arr('nums', a, { range: [s, s + k - 1], hl: { [s + w.indexOf(m)]: 'ok' } }), A.arr('out', R, { hl: { [s]: 'ok' } }), A.vars({ 'numbers read': (s + 1) * k })); } A.step('All windows.', A.arr('Result', R));
}
A.scenario('Changing maximum', 'k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
A.scenario('Falling numbers', 'k = 2', () => run([9, 7, 5, 3, 1], 2));
""",
        ),
        dict(
            name='Max-heap with late removal',
            idea='The largest number is on top; remove it only when it lies outside the window.',
            approach=r"""
**Heap of indices.** Add each index, ordered by its number. Before reading the maximum, remove the top as long as its index is left of the window. Smaller old numbers may stay in the heap; they do no harm.

* Time: **O(n log n)** — each index is added and removed at most once.
* Space: **O(n)** — the heap may keep old indices.
""",
            code=r"""
class SlidingWindowMaximum {
public:
    std::vector<int> maxSlidingWindow(const std::vector<int>& nums, int k) {
        std::vector<int> out(std::ssize(nums) - k + 1);
        auto heapOrder = [&](int a, int b) { return nums[b] > nums[a]; };
        std::priority_queue<int, std::vector<int>, decltype(heapOrder)> heap(heapOrder);
        for (int i = 0; i < std::ssize(nums); ++i) {
            heap.push(i);
            while (heap.top() <= i - k) heap.pop();
            if (i >= k - 1) out[i - k + 1] = nums[heap.top()];
        }
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k) {
  const R = []; let H = []; A.step('The heap is ordered by number, largest first.', A.arr('nums', a)); a.forEach((x, i) => { H.push(i); H.sort((p, q) => a[q] - a[p]); const D = []; while (H[0] <= i - k) D.push(a[H.shift()]); if (i >= k - 1) R.push(a[H[0]]); A.step(`Add ${x}.${D.length ? ` ${D.join(' and ')} on top lies outside: remove it.` : ''}${i >= k - 1 ? ` The maximum is ${a[H[0]]}.` : ''}`, A.arr('nums', a, { range: [Math.max(0, i - k + 1), i], hl: { [H[0]]: 'ok' } }), A.arr('heap', H.map(j => a[j]), { noIdx: true, hl: { 0: 'ok' } }), A.arr('out', R)); }); A.step('All windows.', A.arr('Result', R));
}
A.scenario('Changing maximum', 'k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
A.scenario('Falling numbers', 'k = 2', () => run([9, 7, 5, 3, 1], 2));
""",
        ),
        dict(
            name='Monotonic deque',
            idea='A deque keeps indices of decreasing values; the front is always the window maximum.',
            approach=r"""
**Decreasing deque.** Before pushing index `i`, pop smaller values from the back: they can never be a maximum again. Pop the front
when it falls out of the window. Once the first window is complete, the front holds the maximum.

* Time: **O(n)** — each index enters and leaves the deque once.
* Space: **O(k)** — the deque.
""",
            code=r"""
class SlidingWindowMaximum {
public:
    std::vector<int> maxSlidingWindow(const std::vector<int>& nums, int k) {
        std::vector<int> out(std::ssize(nums) - k + 1);
        std::deque<int> dq;
        for (int i = 0; i < std::ssize(nums); ++i) {
            while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();
            dq.push_back(i);
            if (dq.front() <= i - k) dq.pop_front();
            if (i >= k - 1) out[i - k + 1] = nums[dq.front()];
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, k) {
  const dq = [], out = [];
  A.step(`Window size ${k}. The deque holds indices whose values decrease from front to back.`, A.arr('nums', a), A.arr('deque (values)', []));
  for (let i = 0; i < a.length; i++) {
    const popped = []; while (dq.length && a[dq[dq.length - 1]] <= a[i]) popped.push(a[dq.pop()]);
    dq.push(i);
    let expired = null; if (dq[0] <= i - k) expired = a[dq.shift()];
    if (i >= k - 1) out.push(a[dq[0]]);
    A.step(`Add ${a[i]}.${popped.length ? ` It beats ${popped.join(', ')}, which can never be a maximum again.` : ''}${expired !== null ? ` ${expired} slid out of the window.` : ''}${i >= k - 1 ? ` Window max: ${a[dq[0]]}.` : ''}`, A.arr('nums', a, { range: [Math.max(0, i - k + 1), i], hl: { [dq[0]]: 'ok', [i]: 'cur' } }), A.arr('deque (values)', dq.map(j => a[j]), { hl: { 0: 'ok' } }), A.arr('maxima', out));
  }
}
A.scenario('Classic', 'nums = [1,3,-1,-3,5,3,6,7], k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
""",
        ),
    ],
)
