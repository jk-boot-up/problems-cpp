"""1523. Count Odd Numbers in an Interval Range"""

PROBLEM = dict(
    num=1523,
    slug='count-odd-numbers-in-an-interval-range',
    title='Count Odd Numbers in an Interval Range',
    diff='Easy',
    topic='Math',
    spec=r"""
Return how many odd numbers lie in `[low, high]` (inclusive).

**Example**
```
low = 3, high = 7  → 3   (3, 5, 7)
low = 8, high = 10 → 1   (9)
```

**Constraints**
* `0 <= low <= high <= 10^9`
""",
    test=r"""
static CountOddsInRange solution;

static void count(int low, int high, int expected) { expectEqual(expected, solution.countOdds(low, high)); }

TEST(countTable) {
    count(3, 7, 3);
    count(8, 10, 1);
    count(0, 0, 0);
    count(1, 1, 1);
    count(2, 2, 0);
    count(0, 1000000000, 500000000);
    count(999999999, 1000000000, 1);
}
""",
    versions=[
        dict(
            name='Count one by one',
            idea='Begin at the first odd number and go on in steps of two.',
            approach=r"""
**Simple loop.** `low | 1` is the first odd number that is not below `low`.

* Time: **O(n)** — for a range with `n` numbers.
* Space: **O(1)**
""",
            code=r"""
class CountOddsInRange {
public:
    int countOdds(int low, int high) {
        int count = 0;
        for (int x = low | 1; x <= high; x += 2) ++count;
        return count;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(l, h) {
  const R = [...Array(h - l + 1).keys()].map(i => l + i), H = {}; let c = 0; A.step(`The first odd number is ${l | 1}.`, A.arr('range', R, { noIdx: true })); for (let x = l | 1; x <= h; x += 2) { H[x - l] = 'ok'; c++; A.step(`Count ${x}.`, A.arr('range', R, { noIdx: true, hl: { ...H } }), A.vars({ count: c })); } A.step(`${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Odd ends', '3 to 7', () => run(3, 7));
A.scenario('Even ends', '8 to 14', () => run(8, 14));
""",
        ),
        dict(
            name='Prefix count formula',
            idea='There are (x + 1) / 2 odd numbers in [0, x]; subtract the count below low.',
            approach=r"""
**Prefix counts.** The odd numbers in `[0, x]` number `(x + 1) / 2` (integer division), and those in `[0, low - 1]` number `low / 2`. The
difference is the answer.

* Time: **O(1)** — two divisions.
* Space: **O(1)**.
""",
            code=r"""
class CountOddsInRange {
public:
    int countOdds(int low, int high) { return (high + 1) / 2 - low / 2; }
};
""",
            trace=r"""
function run(low, high) {
  const nums = []; for (let x = low; x <= high; x++) nums.push(x);
  A.step(`Count the odd numbers from ${low} to ${high}.`, A.arr('range', nums, { noIdx: true, hl: Object.fromEntries(nums.map((x, i) => [i, x % 2 ? 'ok' : 'dim'])) }));
  A.step(`Odd numbers in [0, ${high}]: (${high} + 1) / 2 = ${Math.floor((high + 1) / 2)}.`, A.vars({ upTo: Math.floor((high + 1) / 2) }));
  A.step(`Odd numbers in [0, ${low - 1 < 0 ? '−1' : low - 1}]: ${low} / 2 = ${Math.floor(low / 2)}.`, A.vars({ upTo: Math.floor((high + 1) / 2), below: Math.floor(low / 2) }));
  const r = Math.floor((high + 1) / 2) - Math.floor(low / 2);
  A.step(`Difference: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Odd ends', 'low 3, high 7', () => run(3, 7));
A.scenario('Even ends', 'low 8, high 10', () => run(8, 10));
""",
        ),
    ],
)
