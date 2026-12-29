"""84. Largest Rectangle in Histogram"""

PROBLEM = dict(
    num=84,
    slug='largest-rectangle-in-histogram',
    title='Largest Rectangle in Histogram',
    diff='Hard',
    topic='Stack',
    spec=r"""
Bars of width 1 have heights `heights[i]`. Return the area of the largest rectangle that fits inside the histogram.

**Example**
```
[2,1,5,6,2,3] → 10   (heights 5 and 6, width 2)
[2,4]         → 4
```

**Constraints**
* `1 <= heights.length <= 10^5`; `0 <= heights[i] <= 10^4`
""",
    test=r"""
static LargestRectangleHistogram solution;

TEST(examples) {
    expectEqual(10, solution.largestRectangleArea({2, 1, 5, 6, 2, 3}));
    expectEqual(4, solution.largestRectangleArea({2, 4}));
}

TEST(flat) { expectEqual(9, solution.largestRectangleArea({3, 3, 3})); }
""",
    versions=[
        dict(
            name='Extend from each bar',
            idea='For every left end, go right and keep the lowest bar.',
            approach=r"""
**Brute force.** A rectangle from `left` to `right` is as high as the lowest bar in between. For a fixed left end, the lowest bar is updated in one step.

* Time: **O(n²)** — all pairs of ends.
* Space: **O(1)**
""",
            code=r"""
class LargestRectangleHistogram {
public:
    int largestRectangleArea(const std::vector<int>& heights) {
        int best = 0;
        for (int left = 0; left < std::ssize(heights); ++left) {
            int lowest = heights[left];
            for (int right = left; right < std::ssize(heights); ++right) {
                lowest = std::min(lowest, heights[right]);
                best = std::max(best, lowest * (right - left + 1));
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Try every left end.', A.arr('heights', a)); for (let l = 0; l < a.length; l++) { let m = a[l]; for (let r = l; r < a.length; r++) { m = Math.min(m, a[r]); const v = m * (r - l + 1), n = v > b; b = Math.max(b, v); A.step(`${l} to ${r}: ${r - l + 1} wide, ${m} high, area ${v}${n ? ', a new maximum' : ''}.`, A.arr('heights', a, { range: [l, r], hl: { [r]: n ? 'ok' : 'cur' } }), A.vars({ lowest: m, best: b })); } } A.step(`Largest area ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two high bars', '[2,1,5,6,2,3]', () => run([2, 1, 5, 6, 2, 3]));
A.scenario('Rising bars', '[2,4,6]', () => run([2, 4, 6]));
""",
        ),
        dict(
            name='Monotonic stack',
            idea="A monotonic stack of increasing bars; when a shorter bar arrives, each popped bar's widest rectangle is known.",
            approach=r"""
**Increasing stack.** Push indices while heights increase. When `heights[i]` is lower than the top, pop the top bar: its rectangle can
extend right up to `i - 1` and left past the new top, so `width = i - newTop - 1`. A final height-0 sentinel flushes the stack.

* Time: **O(n)** — each bar is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class LargestRectangleHistogram {
public:
    int largestRectangleArea(const std::vector<int>& heights) {
        std::stack<int> stack;
        int best = 0, n = std::ssize(heights);
        for (int i = 0; i <= n; ++i) {
            int h = i == n ? 0 : heights[i];
            while (!stack.empty() && heights[stack.top()] > h) {
                int height = heights[stack.top()];
                stack.pop();
                int left = stack.empty() ? -1 : stack.top();
                best = std::max(best, height * (i - left - 1));
            }
            stack.push(i);
        }
        return best;
    }
};
""",
            trace=r"""
function run(h) {
  const H = Math.max(...h), st = []; let best = 0, rect = null;
  const pic = () => { const g = []; for (let y = H; y >= 1; y--) g.push(h.map(() => '')); return g; };
  const ghl = () => { const o = []; for (let y = H; y >= 1; y--) h.forEach((v, x) => { if (v >= y) o.push([`${H - y},${x}`, rect && x >= rect[0] && x <= rect[1] && y <= rect[2] ? 'water' : st.includes(x) ? 'bar,cur' : 'bar']); }); return o; };
  A.step('Keep a stack of bars in increasing height. A shorter bar ends the rectangles of the taller bars before it.', A.grid('histogram', pic(), { hl: ghl() }), A.stack('stack (indices)', st));
  for (let i = 0; i <= h.length; i++) {
    const cur = i === h.length ? 0 : h[i];
    while (st.length && h[st[st.length - 1]] > cur) {
      const top = st.pop(), left = st.length ? st[st.length - 1] : -1, area = h[top] * (i - left - 1);
      rect = [left + 1, i - 1, h[top]];
      if (area > best) best = area;
      A.step(`${i === h.length ? 'End of input' : `Bar ${i} (${cur}) is shorter`}: pop bar ${top} (height ${h[top]}). It spans ${left + 1}..${i - 1}, area ${h[top]} × ${i - left - 1} = ${area}. Best: ${best}.`, A.grid('histogram', pic(), { hl: ghl() }), A.stack('stack (indices)', st), A.vars({ best }));
    }
    rect = null;
    if (i < h.length) st.push(i);
  }
  A.step(`The largest rectangle has area ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'heights = [2,1,5,6,2,3]', () => run([2, 1, 5, 6, 2, 3]));
""",
        ),
    ],
)
