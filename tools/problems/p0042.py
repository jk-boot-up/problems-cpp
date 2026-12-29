"""42. Trapping Rain Water"""

PROBLEM = dict(
    num=42,
    slug='trapping-rain-water',
    title='Trapping Rain Water',
    diff='Hard',
    topic='Array / String',
    spec=r"""
`height[i]` is the height of a bar of width 1. After it rains, how many units of water are trapped between the bars?

**Example 1**
```
Input:  height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
```

**Example 2**
```
Input:  height = [4,2,0,3,2,5]
Output: 9
```

**Constraints**
* `1 <= n <= 2 * 10^4`
* `0 <= height[i] <= 10^5`
""",
    test=r"""
static TrappingRainWater solution;

TEST(example1) { expectEqual(6, solution.trap({0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1})); }

TEST(example2) { expectEqual(9, solution.trap({4, 2, 0, 3, 2, 5})); }

TEST(noWalls) { expectEqual(0, solution.trap({1, 2, 3})); }
""",
    versions=[
        dict(
            name='Prefix / suffix maximum arrays',
            idea='Precompute the tallest wall to the left and to the right of every bar.',
            approach=r"""
**Precomputed maxima.** `leftMax[i]` = tallest bar in `0..i`, `rightMax[i]` = tallest in `i..n-1`.
Water at `i` = `min(leftMax[i], rightMax[i]) - height[i]`.

* Time: **O(n)** — three linear passes.
* Space: **O(n)** — two arrays of maxima.
""",
            code=r"""
class TrappingRainWater {
public:
    int trap(const std::vector<int>& height) {
        int n = std::ssize(height);
        std::vector<int> leftMax(n);
        std::vector<int> rightMax(n);
        for (int i = 0; i < n; ++i) leftMax[i] = std::max(i > 0 ? leftMax[i - 1] : 0, height[i]);
        for (int i = n - 1; i >= 0; --i) rightMax[i] = std::max(i < n - 1 ? rightMax[i + 1] : 0, height[i]);
        int water = 0;
        for (int i = 0; i < n; ++i) water += std::min(leftMax[i], rightMax[i]) - height[i];
        return water;
    }
};
""",
            trace=r"""
function run(h) {
  const n = h.length, L = [], R = new Array(n);
  h.forEach((v, i) => (L[i] = Math.max(i ? L[i - 1] : 0, v)));
  A.step('leftMax[i]: the tallest bar from the left edge up to i.', A.arr('height', h), A.arr('leftMax', L, { hl: L.map((_, i) => [i, 'sel']) }));
  for (let i = n - 1; i >= 0; i--) R[i] = Math.max(i < n - 1 ? R[i + 1] : 0, h[i]);
  A.step('rightMax[i]: the tallest bar from i to the right edge.', A.arr('height', h), A.arr('leftMax', L), A.arr('rightMax', R, { hl: R.map((_, i) => [i, 'alt']) }));
  let water = 0; const W = [];
  for (let i = 0; i < n; i++) { const w = Math.min(L[i], R[i]) - h[i]; W.push(w); water += w; A.step(`Index ${i}: min(${L[i]}, ${R[i]}) − ${h[i]} = ${w}. Total ${water}.`, A.arr('height', h, { hl: { [i]: 'cur' } }), A.arr('water', W, { hl: { [i]: w ? 'sel' : 'dim' } }), A.vars({ water })); }
  A.step(`Total trapped water: ${water}. The two helper arrays cost O(n) space.`, A.text('Result', water, 'ok'));
}
A.scenario('Basin', 'height = [4,2,0,3,2,5]', () => run([4, 2, 0, 3, 2, 5]));
""",
        ),
        dict(
            name='Two pointers',
            idea='Water above a bar is limited by the lower of the tallest walls on each side; two pointers always move the lower side.',
            approach=r"""
**Two pointers.** Water at `i` is `min(maxLeft, maxRight) - height[i]`. Keep `l` and `r` at the ends with running `leftMax` and
`rightMax`. If `leftMax < rightMax`, the left side is the bottleneck for `l`, so its water is exactly `leftMax - height[l]`.
Add it and move `l` right. Otherwise do the same on the right.

* Time: **O(n)** — each bar is visited once.
* Space: **O(1)** — two pointers and two maxima.
""",
            code=r"""
class TrappingRainWater {
public:
    int trap(const std::vector<int>& height) {
        int l = 0, r = std::ssize(height) - 1, leftMax = 0, rightMax = 0, water = 0;
        while (l < r) {
            leftMax = std::max(leftMax, height[l]);
            rightMax = std::max(rightMax, height[r]);
            if (leftMax < rightMax) {
                water += leftMax - height[l++];
            } else {
                water += rightMax - height[r--];
            }
        }
        return water;
    }
};
""",
            trace=r"""
function run(h) {
  const n = h.length, W = new Array(n).fill(0), H = Math.max(...h);
  let l = 0, r = n - 1, lm = 0, rm = 0, water = 0;
  const pic = () => { const g = []; for (let y = H; y >= 1; y--) g.push(h.map(() => '')); return g; };
  const ghl = (cur) => { const o = []; for (let y = H; y >= 1; y--) h.forEach((v, x) => { if (v >= y) o.push([`${H - y},${x}`, x === cur ? 'bar,cur' : 'bar']); else if (v + W[x] >= y) o.push([`${H - y},${x}`, x === cur ? 'water,cur' : 'water']); }); return o; };
  A.step('Bars are grey and trapped water is blue. Two pointers start at the ends, each with the tallest wall seen on its side.', A.grid('elevation map', pic(), { hl: ghl(-1) }), A.arr('height', h, { ptr: [[l, 'l'], [r, 'r']] }), A.vars({ leftMax: lm, rightMax: rm, water }));
  while (l < r) {
    lm = Math.max(lm, h[l]); rm = Math.max(rm, h[r]);
    if (lm < rm) {
      const w = lm - h[l]; W[l] = w; water += w;
      A.step(`leftMax ${lm} is lower than rightMax ${rm}, so the left side limits index ${l}. Water there is ${lm} − ${h[l]} = ${w}.`, A.grid('elevation map', pic(), { hl: ghl(l) }), A.arr('height', h, { ptr: [[l, 'l'], [r, 'r']], hl: { [l]: 'cur' } }), A.vars({ leftMax: lm, rightMax: rm, water }));
      l++;
    } else {
      const w = rm - h[r]; W[r] = w; water += w;
      A.step(`rightMax ${rm} is not higher than leftMax ${lm}, so the right side limits index ${r}. Water there is ${rm} − ${h[r]} = ${w}.`, A.grid('elevation map', pic(), { hl: ghl(r) }), A.arr('height', h, { ptr: [[l, 'l'], [r, 'r']], hl: { [r]: 'cur' } }), A.vars({ leftMax: lm, rightMax: rm, water }));
      r--;
    }
  }
  A.step(`The pointers met. Total trapped water: ${water}.`, A.grid('elevation map', pic(), { hl: ghl(-1) }), A.text('Result', water, 'ok'));
}
A.scenario('Basin', 'height = [4,2,0,3,2,5]', () => run([4, 2, 0, 3, 2, 5]));
A.scenario('Many pools', 'height = [0,1,0,2,1,0,1,3,2,1,2,1]', () => run([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]));
A.scenario('Edge: staircase holds nothing', 'height = [1,2,3]', () => run([1, 2, 3]));
""",
        ),
    ],
)
