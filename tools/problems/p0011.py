"""11. Container With Most Water"""

PROBLEM = dict(
    num=11,
    slug='container-with-most-water',
    title='Container With Most Water',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
`height[i]` is the height of a vertical line at position `i`. Choose two lines that, together with the x-axis, form a container
holding the most water. Return that maximum amount: `min(height[i], height[j]) × (j - i)`.

**Example 1**
```
Input:  height = [1,8,6,2,5,4,8,3,7]
Output: 49   (lines at 1 and 8: min(8,7) × 7)
```

**Example 2**
```
Input:  height = [1,1]
Output: 1
```

**Constraints**
* `2 <= n <= 10^5`
* `0 <= height[i] <= 10^4`
""",
    test=r"""
static ContainerWithMostWater solution;

TEST(example1) { expectEqual(49, solution.maxArea({1, 8, 6, 2, 5, 4, 8, 3, 7})); }

TEST(twoLines) { expectEqual(1, solution.maxArea({1, 1})); }

TEST(decreasing) { expectEqual(16, solution.maxArea({4, 3, 2, 1, 4})); }
""",
    versions=[
        dict(
            name='Brute force',
            idea='Measure every pair of lines.',
            approach=r"""
**All pairs.** For every `i < j`, the area is `min(h[i], h[j]) * (j - i)`; keep the maximum.

* Time: **O(n²)** — about n²/2 pairs.
* Space: **O(1)** — the best area.
""",
            code=r"""
class ContainerWithMostWater {
public:
    int maxArea(const std::vector<int>& height) {
        int best = 0;
        for (int i = 0; i < std::ssize(height); ++i) {
            for (int j = i + 1; j < std::ssize(height); ++j) {
                best = std::max(best, std::min(height[i], height[j]) * (j - i));
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(h) {
  let best = 0, pairs = 0;
  A.step('Measure every pair of lines.', A.arr('height', h), A.vars({ best }));
  for (let i = 0; i < h.length; i++) for (let j = i + 1; j < h.length; j++) {
    pairs++;
    const area = Math.min(h[i], h[j]) * (j - i), nb = area > best;
    if (nb) best = area;
    A.step(`Lines ${i} and ${j}: min(${h[i]}, ${h[j]}) × ${j - i} = ${area}.${nb ? ' New best.' : ''}`, A.arr('height', h, { range: [i, j], hl: { [i]: 'cur', [j]: nb ? 'ok' : 'cur' } }), A.vars({ best, pairsChecked: pairs }));
  }
  A.step(`Best area ${best} after ${pairs} pairs; the pair count grows quadratically.`, A.text('Result', best, 'ok'));
}
A.scenario('Small input', 'height = [1,8,6,2,7]', () => run([1, 8, 6, 2, 7]));
""",
        ),
        dict(
            name='Two pointers',
            idea='Start with the widest container and always move the shorter wall inward: that is the only move that might help.',
            approach=r"""
**Two pointers.** Start with `l = 0` and `r = n - 1` (maximum width). The area is limited by the shorter wall.
Moving the taller wall inward can only shrink the width without raising the limit, so always move the **shorter** one.

* Time: **O(n)** — each step moves one pointer inward.
* Space: **O(1)** — two pointers and the best area.
""",
            code=r"""
class ContainerWithMostWater {
public:
    int maxArea(const std::vector<int>& height) {
        int l = 0, r = std::ssize(height) - 1, best = 0;
        while (l < r) {
            best = std::max(best, std::min(height[l], height[r]) * (r - l));
            if (height[l] < height[r]) {
                ++l;
            } else {
                --r;
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(h) {
  const H = Math.max(...h);
  let l = 0, r = h.length - 1, best = 0, bl = 0, br = 0;
  const pic = () => { const g = []; for (let y = H; y >= 1; y--) g.push(h.map(() => '')); return g; };
  const ghl = () => { const o = [], lv = Math.min(h[l], h[r]); for (let y = H; y >= 1; y--) h.forEach((v, x) => { const k = `${H - y},${x}`; if (v >= y && (x === l || x === r)) o.push([k, 'bar,cur']); else if (x > l && x < r && y <= lv) o.push([k, 'water']); else if (v >= y) o.push([k, 'bar']); }); return o; };
  A.step('Start with the widest container: the first and last lines.', A.grid('lines', pic(), { hl: ghl() }), A.vars({ best }));
  while (l < r) {
    const area = Math.min(h[l], h[r]) * (r - l);
    if (area > best) { best = area; bl = l; br = r; }
    const moveL = h[l] < h[r];
    A.step(`Lines ${l} and ${r}: the height is min(${h[l]}, ${h[r]}) = ${Math.min(h[l], h[r])}, the width is ${r - l}, so the area is ${area}.${area === best && bl === l && br === r ? ' That is a new best.' : ''} Move the shorter line, on the ${moveL ? 'left' : 'right'}, inward.`, A.grid('lines', pic(), { hl: ghl() }), A.arr('height', h, { ptr: [[l, 'l'], [r, 'r']], hl: { [moveL ? l : r]: 'bad' } }), A.vars({ area, best }));
    if (moveL) l++; else r--;
  }
  l = bl; r = br;
  A.step(`The best container uses lines ${bl} and ${br}, with area ${best}.`, A.grid('lines', pic(), { hl: ghl() }), A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'height = [1,8,6,2,5,4,8,3,7]', () => run([1, 8, 6, 2, 5, 4, 8, 3, 7]));
A.scenario('Edge: equal walls', 'height = [4,3,2,1,4]', () => run([4, 3, 2, 1, 4]));
""",
        ),
    ],
)
