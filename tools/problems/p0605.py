"""605. Can Place Flowers"""

PROBLEM = dict(
    num=605,
    slug='can-place-flowers',
    title='Can Place Flowers',
    diff='Easy',
    topic='Greedy',
    spec=r"""
A flowerbed is an array of `0` (empty) and `1` (planted); flowers may not be adjacent. Return `true` if `n` new flowers can be planted.

**Example**
```
flowerbed = [1,0,0,0,1], n = 1 → true
flowerbed = [1,0,0,0,1], n = 2 → false
```

**Constraints**
* `1 <= flowerbed.length <= 2 * 10^4`
""",
    test=r"""
static CanPlaceFlowers solution;

TEST(examples) {
    expectTrue(solution.canPlaceFlowers({1, 0, 0, 0, 1}, 1));
    expectFalse(solution.canPlaceFlowers({1, 0, 0, 0, 1}, 2));
    expectTrue(solution.canPlaceFlowers({0, 0, 1, 0, 0}, 2));
    expectTrue(solution.canPlaceFlowers({0}, 1));
}
""",
    versions=[
        dict(
            name='Count the gaps',
            idea='A gap of empty places has room for a number that follows directly from its length.',
            approach=r"""
**Formula per gap.** Between two flowers, a gap of `z` empty places has room for `(z - 1) / 2` new flowers. At the edges, there is no neighbour outside: imagine one more empty place there, so that `z` grows by 1. Starting with `z = 1` and adding 1 at the end covers both edges.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class CanPlaceFlowers {
public:
    bool canPlaceFlowers(const std::vector<int>& flowerbed, int n) {
        int empty = 1, room = 0;
        for (int place : flowerbed) {
            if (place == 0) {
                ++empty;
            } else {
                room += (empty - 1) / 2;
                empty = 0;
            }
        }
        room += empty / 2;
        return room >= n;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(F, n) {
  let e = 1, r = 0; A.step('Imagine an empty place before the first one.', A.arr('flowerbed', F), A.vars({ empty: e, room: r })); F.forEach((x, i) => { if (!x) { e++; A.step(`Empty: ${e} in this gap.`, A.arr('flowerbed', F, { hl: { [i]: 'cur' } }), A.vars({ empty: e, room: r })); } else { const g = e ? Math.floor((e - 1) / 2) : 0; r += g; A.step(`A flower ends the gap: (${e} - 1) / 2 gives room for ${g}.`, A.arr('flowerbed', F, { hl: { [i]: 'ok' } }), A.vars({ empty: e, room: r })); e = 0; } }); const g = Math.floor(e / 2); r += g; A.step(`The last gap with ${e} and one imagined place: room for ${g}.`, A.arr('flowerbed', F), A.vars({ room: r, n })); const o = r >= n; A.step(`Room for ${r}, wanted ${n}.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Two flowers at the edges', '[0,0,1,0,0], n = 2', () => run([0, 0, 1, 0, 0], 2));
A.scenario('Not enough room', '[1,0,0,0,1], n = 2', () => run([1, 0, 0, 0, 1], 2));
""",
        ),
        dict(
            name='Greedy left to right',
            idea='Plant greedily in every empty plot whose neighbours are empty too.',
            approach=r"""
**Greedy.** Scan left to right; plant in plot `i` when it and both neighbours (treating the ends as empty) are `0`. Planting as early as
possible never blocks a better arrangement.

* Time: **O(n)** — one pass.
* Space: **O(1)** — works on a copy only to avoid changing the input.
""",
            code=r"""
class CanPlaceFlowers {
public:
    bool canPlaceFlowers(const std::vector<int>& flowerbed, int n) {
        std::vector<int> bed = flowerbed;
        for (int i = 0; i < std::ssize(bed) && n > 0; ++i) {
            bool leftEmpty = i == 0 || bed[i - 1] == 0;
            bool rightEmpty = i == std::ssize(bed) - 1 || bed[i + 1] == 0;
            if (bed[i] == 0 && leftEmpty && rightEmpty) {
                bed[i] = 1;
                --n;
            }
        }
        return n <= 0;
    }
};
""",
            trace=r"""
function run(bed0, n) {
  const bed = bed0.slice(); let left = n;
  A.step(`Plant ${n} flower${n > 1 ? 's' : ''} wherever a plot and both neighbours are empty.`, A.arr('flowerbed', bed));
  for (let i = 0; i < bed.length && left > 0; i++) {
    const ok = bed[i] === 0 && (i === 0 || bed[i - 1] === 0) && (i === bed.length - 1 || bed[i + 1] === 0);
    if (ok) { bed[i] = 1; left--; }
    A.step(ok ? `Plot ${i} and its neighbours are empty: plant here. ${left} left to plant.` : `Plot ${i}: ${bed[i] ? 'already planted' : 'a neighbour is planted'}.`, A.arr('flowerbed', bed, { hl: { [i]: ok ? 'ok' : 'dim' } }));
  }
  A.step(left <= 0 ? 'All flowers fit.' : `${left} flower${left > 1 ? 's' : ''} could not be placed.`, A.text('Result', String(left <= 0), left <= 0 ? 'ok' : 'bad'));
}
A.scenario('Two flowers', 'flowerbed = [0,0,1,0,0], n = 2', () => run([0, 0, 1, 0, 0], 2));
""",
        ),
    ],
)
