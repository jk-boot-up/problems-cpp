"""3483. Unique 3-Digit Even Numbers"""

PROBLEM = dict(
    num=3483,
    slug='unique-3-digit-even-numbers',
    title='Unique 3-Digit Even Numbers',
    diff='Easy',
    topic='Enumeration',
    spec=r"""
Return how many different even three-digit numbers can be formed from the given digits. Each digit can be used as often as it occurs; no leading zero.

**Example**
```
[1,2,3,4] → 12
[0,2,2]   → 2   (202, 220)
[6,6,6]   → 1
```

**Constraints**
* `3` to `10` digits
""",
    test=r"""
static ThreeDigitEven solution;

TEST(examples) {
    expectEqual(12, solution.totalNumbers({1, 2, 3, 4}));
    expectEqual(2, solution.totalNumbers({0, 2, 2}));
    expectEqual(1, solution.totalNumbers({6, 6, 6}));
    expectEqual(0, solution.totalNumbers({1, 3, 5}));
}
""",
    versions=[
        dict(
            name='Choose three places',
            idea='Form all numbers with three nested loops and collect them in a set.',
            approach=r"""
**Set against duplicates.** Three different indices give the digits. If a digit occurs twice, the same number is formed several times, so a set is needed.

* Time: **O(n³)** — all ordered triples.
* Space: **O(1)** — at most 450 numbers in the set.
""",
            code=r"""
class ThreeDigitEven {
public:
    int totalNumbers(const std::vector<int>& digits) {
        MyHashSet<int> found;
        int n = std::ssize(digits);
        for (int a = 0; a < n; ++a) {
            for (int b = 0; b < n; ++b) {
                for (int c = 0; c < n; ++c) {
                    if (a == b || b == c || a == c || digits[a] == 0 || digits[c] % 2 == 1) continue;
                    found.insert(100 * digits[a] + 10 * digits[b] + digits[c]);
                }
            }
        }
        return std::ssize(found);
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(D) {
  const F = new Set(), n = D.length; A.step('The first digit is not 0, the last one is even.', A.arr('digits', D)); for (let a = 0; a < n; a++) for (let b = 0; b < n; b++) for (let c = 0; c < n; c++) { if (a === b || b === c || a === c || !D[a] || D[c] % 2) continue; const x = 100 * D[a] + 10 * D[b] + D[c], o = !F.has(x); F.add(x); A.step(`${x}${o ? '' : ' is already in the set'}.`, A.arr('digits', D, { hl: { [a]: 'cur', [b]: 'alt', [c]: 'ok' } }), A.arr('found', [...F], { noIdx: true, hl: { [[...F].indexOf(x)]: o ? 'ok' : 'sel' } })); } A.step(`${F.size} number${F.size === 1 ? '' : 's'}.`, A.text('Result', F.size, F.size ? 'ok' : 'bad'));
}
A.scenario('Four different digits', '[1,2,3,4]', () => run([1, 2, 3, 4]));
A.scenario('Equal digits', '[0,2,2]', () => run([0, 2, 2]));
""",
        ),
        dict(
            name='Test all even numbers',
            idea='Only 450 numbers are possible; check whether the digits are sufficient for each one.',
            approach=r"""
**Turn the question around.** Count the available digits. For each even number from 100 to 998, take its digits from the stock and test that nothing becomes negative. Each number is tested once, so no duplicates are possible.

* Time: **O(1)** — 450 numbers, plus one pass over the digits.
* Space: **O(1)** — ten counters.
""",
            code=r"""
class ThreeDigitEven {
public:
    int totalNumbers(const std::vector<int>& digits) {
        std::vector<int> stock(10);
        for (int d : digits) ++stock[d];
        int count = 0;
        for (int x = 100; x < 1000; x += 2) {
            int a = x / 100, b = x / 10 % 10, c = x % 10;
            --stock[a];
            --stock[b];
            --stock[c];
            if (stock[a] >= 0 && stock[b] >= 0 && stock[c] >= 0) ++count;
            ++stock[a];
            ++stock[b];
            ++stock[c];
        }
        return count;
    }
};
""",
            trace=r"""
function run(D) {
  const S = new Array(10).fill(0); D.forEach(d => S[d]++); const F = []; A.step('Count the digits.', A.arr('digits', D, { noIdx: true }), A.arr('stock', S)); for (let h = 1; h < 10; h++) { const G = []; for (let x = 100 * h; x < 100 * h + 100; x += 2) { const T = S.slice(); [...String(x)].forEach(c => T[c]--); if (T.every(c => c >= 0)) G.push(x); } F.push(...G); if (S[h] || h === 9) A.step(S[h] ? `${100 * h} to ${100 * h + 98}: ${G.length ? G.join(', ') : 'nothing fits'}.` : `${100 * h} to ${100 * h + 98}: there is no ${h}.`, A.arr('stock', S, { hl: { [h]: S[h] ? 'cur' : 'bad' } }), A.arr('found', F, { noIdx: true })); } A.step('All even numbers were tested.', A.arr('found', F, { noIdx: true })); A.step(`${F.length} number${F.length === 1 ? '' : 's'}.`, A.text('Result', F.length, F.length ? 'ok' : 'bad'));
}
A.scenario('Four different digits', '[1,2,3,4]', () => run([1, 2, 3, 4]));
A.scenario('With a zero', '[0,2,2]', () => run([0, 2, 2]));
""",
        ),
    ],
)
