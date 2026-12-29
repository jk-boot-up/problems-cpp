"""1015. Smallest Integer Divisible by K"""

PROBLEM = dict(
    num=1015,
    slug='smallest-integer-divisible-by-k',
    title='Smallest Integer Divisible by K',
    diff='Medium',
    topic='Math',
    spec=r"""
Return the length of the smallest number that consists only of the digit 1 and is divisible by `k`, or -1.

**Example**
```
1 → 1
2 → -1
3 → 3   (111)
```

**Constraints**
* `1 <= k <= 10^5`
""",
    test=r"""
static SmallestRepunit solution;

TEST(examples) {
    expectEqual(1, solution.smallestRepunitDivByK(1));
    expectEqual(-1, solution.smallestRepunitDivByK(2));
    expectEqual(3, solution.smallestRepunitDivByK(3));
    expectEqual(6, solution.smallestRepunitDivByK(7));
    expectEqual(-1, solution.smallestRepunitDivByK(5));
    expectEqual(45, solution.smallestRepunitDivByK(99999));
}
""",
    versions=[
        dict(
            name='Remember all remainders',
            idea='Stop when a remainder comes back.',
            approach=r"""
**Cycle detection.** No knowledge about 2 and 5 is needed: if a remainder repeats before 0 appears, everything after it repeats too.

* Time: **O(k)** — at most `k` different remainders.
* Space: **O(k)** — the marks.
""",
            code=r"""
class SmallestRepunit {
public:
    int smallestRepunitDivByK(int k) {
        std::vector<bool> seen(k);
        int remainder = 0;
        for (int length = 1;; ++length) {
            remainder = (10 * remainder + 1) % k;
            if (remainder == 0) return length;
            if (seen[remainder]) return -1;
            seen[remainder] = true;
        }
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(k) {
  const S = []; let r = 0; A.step(`Mark the remainders for ${k}.`, A.vars({ k })); for (let l = 1; ; l++) { r = (10 * r + 1) % k; const d = S.indexOf(r); if (d < 0) S.push(r); A.step(`${'1'.repeat(l)} mod ${k} = ${r}${d >= 0 ? ': seen before' : ''}.`, A.arr('remainders', S, { hl: { [d >= 0 ? d : S.length - 1]: d >= 0 ? 'bad' : r ? 'cur' : 'ok' } })); if (!r) { A.step(`Divisible: length ${l}.`, A.text('Result', l, 'ok')); return; } if (d >= 0) { A.step('From here on, everything repeats.', A.text('Result', -1, 'bad')); return; } }
}
A.scenario('Remainders repeat', 'k = 12', () => run(12));
A.scenario('Six ones', 'k = 7', () => run(7));
""",
        ),
        dict(
            name='Follow the remainder',
            idea='Appending a 1 changes only the remainder, and there are at most k of them.',
            approach=r"""
**Keep the number small.** From `n` to `10n + 1`, the remainder goes from `r` to `(10r + 1) mod k`. After `k` steps without a 0, some remainder has occurred twice, so the sequence repeats and never reaches 0. This happens exactly if `k` is divisible by 2 or 5.

* Time: **O(k)** — at most `k` steps.
* Space: **O(1)**
""",
            code=r"""
class SmallestRepunit {
public:
    int smallestRepunitDivByK(int k) {
        if (k % 2 == 0 || k % 5 == 0) return -1;
        int remainder = 1 % k, length = 1;
        while (remainder != 0) {
            remainder = (10 * remainder + 1) % k;
            ++length;
        }
        return length;
    }
};
""",
            trace=r"""
function run(k) {
  A.step(`Find a number of ones that is divisible by ${k}.`, A.vars({ k })); A.step(`${k} is ${k % 2 && k % 5 ? 'not ' : ''}divisible by 2 or 5.`, A.vars({ 'k mod 2': k % 2, 'k mod 5': k % 5 })); if (k % 2 === 0 || k % 5 === 0) { A.step('Numbers of ones end in 1, multiples of 2 and 5 do not.', A.vars({ k })); A.step('So there is no such number.', A.vars({ k })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } let r = 1 % k, l = 1; const R = [r]; A.step(`1 mod ${k} = ${r}.`, A.chars('number', '1'), A.arr('remainders', R)); while (r) { const q = r; r = (10 * r + 1) % k; l++; R.push(r); A.step(`(10 · ${q} + 1) mod ${k} = ${r}.`, A.chars('number', '1'.repeat(l)), A.arr('remainders', R, { hl: { [l - 1]: r ? 'cur' : 'ok' } })); } A.step(`${'1'.repeat(l)} is divisible by ${k}: length ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Six ones', 'k = 7', () => run(7));
A.scenario('Sixteen ones', 'k = 17', () => run(17));
A.scenario('Impossible', 'k = 10', () => run(10));
""",
        ),
    ],
)
