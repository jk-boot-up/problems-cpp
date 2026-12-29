"""788. Rotated Digits"""

PROBLEM = dict(
    num=788,
    slug='rotated-digits',
    title='Rotated Digits',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Rotating by 180° keeps 0, 1, 8, swaps 2 with 5 and 6 with 9, and makes 3, 4, 7 invalid. A number is good if all its digits stay valid and the number changes. Return how many numbers from 1 to `n` are good.

**Example**
```
10 → 4   (2, 5, 6, 9)
1  → 0
2  → 1
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static RotatedDigits solution;

TEST(examples) {
    expectEqual(4, solution.rotatedDigits(10));
    expectEqual(0, solution.rotatedDigits(1));
    expectEqual(1, solution.rotatedDigits(2));
    expectEqual(40, solution.rotatedDigits(100));
    expectEqual(247, solution.rotatedDigits(857));
}
""",
    versions=[
        dict(
            name='Check every number',
            idea='Look at all digits of each number.',
            approach=r"""
**Brute force.** Reject a number with 3, 4 or 7; accept it if it has at least one of 2, 5, 6, 9.

* Time: **O(n log n)** — up to five digits per number.
* Space: **O(1)**
""",
            code=r"""
class RotatedDigits {
public:
    int rotatedDigits(int n) {
        int good = 0;
        for (int i = 1; i <= n; ++i) {
            bool valid = true, changed = false;
            for (int x = i; x > 0; x /= 10) {
                int d = x % 10;
                if (d == 3 || d == 4 || d == 7) valid = false;
                if (d == 2 || d == 5 || d == 6 || d == 9) changed = true;
            }
            if (valid && changed) ++good;
        }
        return good;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a, b) {
  let g = 0; A.step(`Check the digits of each number from ${a} to ${b}.`, A.arr('invalid digits', [3, 4, 7], { noIdx: true }), A.arr('changing digits', [2, 5, 6, 9], { noIdx: true })); for (let i = a; i <= b; i++) { const s = String(i), v = !/[347]/.test(s), c = /[2569]/.test(s); if (v && c) g++; A.step(`${i}: ${v ? (c ? 'good' : 'unchanged') : 'invalid'}.`, A.chars('digits', s, { hl: Object.fromEntries([...s].map((d, k) => [k, /[347]/.test(d) ? 'bad' : /[2569]/.test(d) ? 'ok' : ''])) }), A.vars({ good: g })); } A.step(`${g} good numbers in this range.`, A.text('Result', g, 'ok'));
}
A.scenario('Two-digit numbers', '80 to 90', () => run(80, 90));
""",
        ),
        dict(
            name='Reuse the result without the last digit',
            idea='A number is good if its front part or its last digit changes and neither is invalid.',
            approach=r"""
**Three states.** 0 = unchanged, 1 = changed, 2 = invalid. The state of `i` is the larger of the state of `i / 10` and the state of the digit `i % 10`: invalid beats changed, and changed beats unchanged. Count the numbers with state 1.

* Time: **O(n)** — constant work per number.
* Space: **O(n)** — the states.
""",
            code=r"""
class RotatedDigits {
public:
    int rotatedDigits(int n) {
        std::vector<int> digit = {0, 0, 1, 2, 2, 1, 1, 2, 0, 1};
        std::vector<int> state(n + 1);
        int good = 0;
        for (int i = 1; i <= n; ++i) {
            state[i] = std::max(state[i / 10], digit[i % 10]);
            if (state[i] == 1) ++good;
        }
        return good;
    }
};
""",
            trace=r"""
function run(n) {
  const D = [0, 0, 1, 2, 2, 1, 1, 2, 0, 1], N = ['unchanged', 'changed', 'invalid'], s = [0]; let g = 0; A.step('Every digit has a state: 0 unchanged, 1 changed, 2 invalid.', A.arr('digit state', D)); for (let i = 1; i <= n; i++) { s[i] = Math.max(s[Math.floor(i / 10)], D[i % 10]); if (s[i] === 1) g++; A.step(i < 10 ? `${i} is ${N[s[i]]}.` : `${i}: front ${Math.floor(i / 10)} is ${N[s[Math.floor(i / 10)]]}, last digit ${i % 10} is ${N[D[i % 10]]}, so ${N[s[i]]}.`, A.arr('state', s, { hl: { [i]: s[i] === 1 ? 'ok' : s[i] ? 'bad' : 'cur', ...(i > 9 ? { [Math.floor(i / 10)]: 'alt' } : {}) } }), A.vars({ good: g })); } A.step(`${g} good numbers.`, A.text('Result', g, 'ok'));
}
A.scenario('Up to ten', 'n = 10', () => run(10));
A.scenario('Two digits', 'n = 25', () => run(25));
""",
        ),
    ],
)
