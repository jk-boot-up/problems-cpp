"""1963. Minimum Number of Swaps to Make the String Balanced"""

PROBLEM = dict(
    num=1963,
    slug='minimum-number-of-swaps-to-make-the-string-balanced',
    title='Minimum Number of Swaps to Make the String Balanced',
    diff='Medium',
    topic='Greedy',
    spec=r"""
`s` has as many `[` as `]`. You may swap any two characters. Return the minimum number of swaps to make it balanced.

**Example**
```
"][]["   → 1
"]]][[[" → 2
"[]"     → 0
```

**Constraints**
* `2 <= n <= 10^6`
""",
    test=r"""
static MinSwapsBalanced solution;

TEST(examples) {
    expectEqual(1, solution.minSwaps("][]["));
    expectEqual(2, solution.minSwaps("]]][[["));
    expectEqual(0, solution.minSwaps("[]"));
    expectEqual(1, solution.minSwaps(std::string("]]][[[").substr(1, 5 - 1)));
}
""",
    versions=[
        dict(
            name='Perform the swaps',
            idea='Whenever the balance falls below zero, swap that bracket with the last opening one.',
            approach=r"""
**Two pointers.** Scan with a balance. If a `]` makes it negative, search from the right for the last `[` and swap. The right pointer only moves left.

* Time: **O(n)** — both pointers together pass the string once.
* Space: **O(n)** — an array of characters.
""",
            code=r"""
class MinSwapsBalanced {
public:
    int minSwaps(const std::string& s) {
        std::string c = s;
        int swaps = 0, balance = 0, right = std::ssize(c) - 1;
        for (int i = 0; i < std::ssize(c); ++i) {
            balance += c[i] == '[' ? 1 : -1;
            if (balance >= 0) continue;
            while (c[right] != '[') --right;
            c[i] = '[';
            c[right] = ']';
            ++swaps;
            balance = 1;
        }
        return swaps;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const c = [...s]; let b = 0, r = c.length - 1, n = 0; A.step('Keep a balance; it must never go below zero.', A.chars('s', c.join(''))); for (let i = 0; i < c.length; i++) { b += c[i] === '[' ? 1 : -1; if (b < 0) { while (c[r] !== '[') r--; [c[i], c[r]] = ['[', ']']; n++; b = 1; A.step(`Below zero at ${i}: swap with the last '[' at ${r}.`, A.chars('s', c.join(''), { hl: { [i]: 'ok', [r]: 'ok' } }), A.vars({ balance: b, swaps: n })); } else A.step(`Balance ${b}.`, A.chars('s', c.join(''), { hl: { [i]: 'cur' } }), A.vars({ balance: b, swaps: n })); } A.step(`${n} swaps.`, A.text('Result', n, 'ok'));
}
A.scenario('Three unmatched', '"]]][[["', () => run(']]][[['));
""",
        ),
        dict(
            name='Count unmatched brackets',
            idea='After removing all matched pairs only ]]]…[[[ is left, and one swap repairs two pairs.',
            approach=r"""
**What is left over.** Count open brackets; a `]` without an open one is unmatched. With `u` unmatched closing brackets the rest looks like `]…][…[`. Swapping the first `]` with the last `[` fixes two of them, so `(u + 1) / 2` swaps are needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MinSwapsBalanced {
public:
    int minSwaps(const std::string& s) {
        int open = 0, unmatched = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (s[i] == '[') ++open;
            else if (open > 0) --open;
            else ++unmatched;
        }
        return (unmatched + 1) / 2;
    }
};
""",
            trace=r"""
function run(s) {
  let o = 0, u = 0; const hl = {}; A.step('Match closing brackets with open ones.', A.chars('s', s)); [...s].forEach((c, i) => { let say; if (c === '[') { o++; say = `Open: ${o} waiting.`; } else if (o) { o--; say = 'Closes an open bracket.'; } else { u++; hl[i] = 'bad'; say = 'Nothing to close: unmatched.'; } A.step(say, A.chars('s', s, { hl: { ...hl, ...(hl[i] ? {} : { [i]: 'cur' }) } }), A.vars({ open: o, unmatched: u })); }); A.step(`${u} unmatched; each swap fixes two: ${Math.ceil(u / 2)} swap${Math.ceil(u / 2) === 1 ? '' : 's'}.`, A.text('Result', Math.ceil(u / 2), 'ok'));
}
A.scenario('Three unmatched', '"]]][[["', () => run(']]][[['));
A.scenario('One swap', '"][]["', () => run('][]['));
""",
        ),
    ],
)
