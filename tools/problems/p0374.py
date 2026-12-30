"""374. Guess Number Higher or Lower"""

PROBLEM = dict(
    num=374,
    slug='guess-number-higher-or-lower',
    title='Guess Number Higher or Lower',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
A number `pick` is chosen from `1..n`. The API `guess(num)` returns `-1` if `num > pick`, `1` if `num < pick`, `0` if correct. Return `pick`.
(Here the API is a method of the same class, initialised with the hidden pick.)

**Example**
```
n = 10, pick = 6 → 6,   n = 1, pick = 1 → 1
```

**Constraints**
* `1 <= pick <= n <= 2^31 - 1`
""",
    test=r"""
static void finds(int n, int pick) { expectEqual(pick, GuessNumber(pick).guessNumber(n)); }

TEST(findsTable) {
    finds(10, 6);
    finds(1, 1);
    finds(2, 2);
    finds(2147483647, 2147483647);
    finds(2126753390, 1702766719);
}
""",
    versions=[
        dict(
            name='Two guesses per round',
            idea='Divide the range into three parts and ask at both borders.',
            approach=r"""
**Ternary search.** Two guesses tell in which third the number is. A round keeps one third, but needs two questions, so it is slightly slower than halving: 2 · log₃ n is more than log₂ n.

* Time: **O(log n)** — up to 2 · log₃ n guesses.
* Space: **O(1)**
""",
            code=r"""
class GuessNumber {
    int pick = 0;

public:
    explicit GuessNumber(int pick) : pick(pick) {}

private:
    int guess(int num) { return (pick > num) - (pick < num); }

public:
    int guessNumber(int n) {
        int low = 1, high = n;
        while (true) {
            int third = (high - low) / 3, a = low + third, b = high - third;
            int first = guess(a), second = guess(b);
            if (first == 0) return a;
            if (second == 0) return b;
            if (first < 0) high = a - 1;
            else if (second > 0) low = b + 1;
            else {
                low = a + 1;
                high = b - 1;
            }
        }
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n, p) {
  const V = [...Array(n).keys()].map(i => i + 1); let l = 1, h = n, g = 0; A.step(`The number is between 1 and ${n}.`, A.arr('numbers', V, { noIdx: true })); for (;;) { const t = Math.floor((h - l) / 3), a = l + t, b = h - t; g += 2; const W = x => (p === x ? 'correct' : p < x ? 'too high' : 'too low'); A.step(`Guess ${a}: ${W(a)}. Guess ${b}: ${W(b)}.`, A.arr('numbers', V, { noIdx: true, range: [l - 1, h - 1], hl: { [a - 1]: p === a ? 'ok' : 'cur', [b - 1]: p === b ? 'ok' : 'cur' } }), A.vars({ guesses: g })); if (p === a || p === b) { A.step(`It is ${p}.`, A.text('Result', p, 'ok')); return; } if (p < a) h = a - 1; else if (p > b) l = b + 1; else { l = a + 1; h = b - 1; } A.step(`Continue between ${l} and ${h}.`, A.arr('numbers', V, { noIdx: true, range: [l - 1, h - 1] }), A.vars({ guesses: g })); }
}
A.scenario('Twenty numbers', 'the number is 13', () => run(20, 13));
A.scenario('Number at the end', '15 numbers, it is 14', () => run(15, 14));
""",
        ),
        dict(
            name='Binary search on the hint',
            idea='Binary search guided by the hint: too high, too low, or correct.',
            approach=r"""
**Binary search.** Halve `[lo, hi]` according to `guess(mid)`, with `mid = lo + (hi - lo) / 2`, so `lo + hi` never overflows.

* Time: **O(log n)** — about 31 guesses at most.
* Space: **O(1)** — two bounds.
""",
            code=r"""
class GuessNumber {
    int pick = 0;

public:
    explicit GuessNumber(int pick) : pick(pick) {}

    /** The game's API: -1 if num is too high, 1 if too low, 0 if correct. */
    int guess(int num) { return (pick > num) - (pick < num); }

    int guessNumber(int n) {
        int lo = 1, hi = n;
        while (true) {
            int mid = std::midpoint(lo, hi);
            int r = guess(mid);
            if (r == 0) return mid;
            if (r < 0) hi = mid - 1;
            else lo = mid + 1;
        }
    }
};
""",
            trace=r"""
function run(n, pick) {
  let lo = 1, hi = n, tries = 0;
  const nums = [...Array(n)].map((_, i) => i + 1);
  while (true) {
    const mid = (lo + hi) >> 1; tries++;
    const r = Math.sign(pick - mid);
    A.step(`Guess ${mid}: ${r === 0 ? 'correct' : r < 0 ? 'too high, so search below' : 'too low, so search above'}.`, A.arr('1..n', nums, { range: [lo - 1, hi - 1], hl: { [mid - 1]: r === 0 ? 'ok' : 'cur' }, noIdx: true }), A.vars({ guesses: tries }));
    if (r === 0) { A.step(`Found ${mid} in ${tries} guesses.`, A.text('Result', mid, 'ok')); return; }
    if (r < 0) hi = mid - 1; else lo = mid + 1;
  }
}
A.scenario('n = 20', 'pick = 13', () => run(20, 13));
""",
        ),
    ],
)
