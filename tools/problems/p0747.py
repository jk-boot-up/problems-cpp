"""747. Largest Number At Least Twice of Others"""

PROBLEM = dict(
    num=747,
    slug='largest-number-at-least-twice-of-others',
    title='Largest Number At Least Twice of Others',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
The largest value in `nums` is unique. Return its index if it is at least twice every other value, otherwise `-1`.

**Example**
```
[3,6,1,0] → 1,   [1,2,3,4] → -1
```

**Constraints**
* `2 <= nums.length <= 50`
""",
    test=r"""
static LargestAtLeastTwice solution;

TEST(examples) {
    expectEqual(1, solution.dominantIndex({3, 6, 1, 0}));
    expectEqual(-1, solution.dominantIndex({1, 2, 3, 4}));
    expectEqual(0, solution.dominantIndex({1, 0}));
}
""",
    versions=[
        dict(
            name='Test each number',
            idea='Compare the double of all others with each candidate.',
            approach=r"""
**Brute force.** At most one number can be twice as large as every other one. For most candidates, the test ends early.

* Time: **O(n²)** — a full comparison for each candidate in the worst case.
* Space: **O(1)**
""",
            code=r"""
class LargestAtLeastTwice {
public:
    int dominantIndex(const std::vector<int>& nums) {
        for (int i = 0; i < std::ssize(nums); ++i) {
            int j = 0;
            while (j < std::ssize(nums) && (j == i || nums[i] >= 2 * nums[j])) ++j;
            if (j == std::ssize(nums)) return i;
        }
        return -1;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Test each number as the candidate.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const j = a.findIndex((x, k) => k !== i && a[i] < 2 * x); A.step(j < 0 ? `${a[i]} is at least twice every other number.` : `${a[i]} is smaller than 2 · ${a[j]}.`, A.arr('nums', a, { hl: { [i]: j < 0 ? 'ok' : 'cur', ...(j < 0 ? {} : { [j]: 'bad' }) } })); if (j < 0) { A.step(`Index ${i}.`, A.text('Result', i, 'ok')); return; } } A.step('No number fits.', A.text('Result', -1, 'bad'));
}
A.scenario('Large enough', '[3,6,1,0]', () => run([3, 6, 1, 0]));
A.scenario('Not large enough', '[1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
        dict(
            name='Track the top two',
            idea='Only the second-largest value needs checking: largest ≥ 2 × second largest.',
            approach=r"""
**Top two.** One pass tracks the largest (and its index) and the second largest; compare `largest >= 2 × second`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — three variables.
""",
            code=r"""
class LargestAtLeastTwice {
public:
    int dominantIndex(const std::vector<int>& nums) {
        int best = -1, second = -1, idx = -1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] > best) {
                second = best;
                best = nums[i];
                idx = i;
            } else if (nums[i] > second) {
                second = nums[i];
            }
        }
        return best >= 2 * second ? idx : -1;
    }
};
""",
            trace=r"""
function run(a) {
  const s = a.map((v, i) => [v, i]).sort((x, y) => y[0] - x[0]), [b, bi] = s[0], sec = s[1][0];
  A.step(`The largest is ${b} at index ${bi}; the second largest is ${sec}.`, A.arr('nums', a, { hl: { [bi]: 'sel', [s[1][1]]: 'alt' } }));
  const ok = b >= 2 * sec;
  A.step(`${b} ${ok ? '≥' : '<'} 2 × ${sec} = ${2 * sec}. ${ok ? 'It dominates every other value.' : 'Not dominant.'}`, A.text('Result', ok ? bi : -1, ok ? 'ok' : 'bad'));
}
A.scenario('Dominant', 'nums = [3,6,1,0]', () => run([3, 6, 1, 0]));
A.scenario('Not dominant', 'nums = [1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
    ],
)
