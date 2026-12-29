"""941. Valid Mountain Array"""

PROBLEM = dict(
    num=941,
    slug='valid-mountain-array',
    title='Valid Mountain Array',
    diff='Easy',
    topic='Array',
    spec=r"""
An array is a mountain if it has at least 3 elements, first rises strictly and then falls strictly, both at least once. Return whether `arr` is one.

**Example**
```
[2,1]     → false
[3,5,5]   → false
[0,3,2,1] → true
```

**Constraints**
* `1 <= arr.length <= 10^4`
""",
    test=r"""
static ValidMountain solution;

TEST(examples) {
    expectFalse(solution.validMountainArray({2, 1}));
    expectFalse(solution.validMountainArray({3, 5, 5}));
    expectTrue(solution.validMountainArray({0, 3, 2, 1}));
    expectFalse(solution.validMountainArray({1, 2, 3}));
    expectFalse(solution.validMountainArray({5}));
    expectFalse(solution.validMountainArray({1, 3, 2, 4, 1}));
}
""",
    versions=[
        dict(
            name='Walk up, then down',
            idea='A single pointer climbs to the peak and descends on the other side.',
            approach=r"""
**One walk.** After climbing, the pointer must have left the start and not reached the end. After the descent, it must stand at the last index.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class ValidMountain {
public:
    bool validMountainArray(const std::vector<int>& arr) {
        int i = 0, last = std::ssize(arr) - 1;
        while (i < last && arr[i] < arr[i + 1]) ++i;
        if (i == 0 || i == last) return false;
        while (i < last && arr[i] > arr[i + 1]) ++i;
        return i == last;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  let i = 0; const e = a.length - 1, V = c => A.arr('arr', a, { hl: { [i]: c || 'cur' } }); A.step('Start on the left.', V()); while (i < e && a[i] < a[i + 1]) { i++; A.step(`Up to ${a[i]}.`, V()); } const p = i; A.step(p === 0 || p === e ? 'There is no way up and down.' : `Peak ${a[p]}.`, V('ok')); let o = p > 0 && p < e; if (o) { while (i < e && a[i] > a[i + 1]) { i++; A.step(`Down to ${a[i]}.`, V()); } o = i === e; if (!o) A.step(`${a[i + 1]} is not lower than ${a[i]}.`, V('bad')); } A.step(o ? 'A mountain.' : 'Not a mountain.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Mountain', '[0,3,5,2,1]', () => run([0, 3, 5, 2, 1]));
A.scenario('Two peaks', '[1,3,2,4,1]', () => run([1, 3, 2, 4, 1]));
""",
        ),
        dict(
            name='Climb from both sides',
            idea='One climber starts on the left, one on the right; they must meet at the same peak.',
            approach=r"""
**Two pointers.** Both go up as long as the next value is larger. In a mountain, they stop at the same index, and it is not one of the ends.

* Time: **O(n)** — each pointer passes the array at most once.
* Space: **O(1)**
""",
            code=r"""
class ValidMountain {
public:
    bool validMountainArray(const std::vector<int>& arr) {
        int left = 0, right = std::ssize(arr) - 1;
        while (left + 1 < std::ssize(arr) && arr[left] < arr[left + 1]) ++left;
        while (right > 0 && arr[right - 1] > arr[right]) --right;
        return left == right && left > 0 && right < std::ssize(arr) - 1;
    }
};
""",
            trace=r"""
function run(a) {
  let l = 0, r = a.length - 1; const V = () => A.arr('arr', a, { hl: { [r]: 'alt', [l]: l === r ? 'ok' : 'cur' } }); A.step('Two climbers at both ends.', V()); while (l + 1 < a.length && a[l] < a[l + 1]) { l++; A.step(`The left one climbs to ${a[l]}.`, V()); } while (r > 0 && a[r - 1] > a[r]) { r--; A.step(`The right one climbs to ${a[r]}.`, V()); } const o = l === r && l > 0 && r < a.length - 1; A.step(l !== r ? `They stop at different places, ${l} and ${r}.` : o ? `They meet at index ${l}.` : `They meet at the end of the array.`, V()); A.step(o ? 'A mountain.' : 'Not a mountain.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Mountain', '[0,3,5,2,1]', () => run([0, 3, 5, 2, 1]));
A.scenario('Two peaks', '[1,3,2,4,1]', () => run([1, 3, 2, 4, 1]));
A.scenario('Only rising', '[1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
    ],
)
