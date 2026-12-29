"""860. Lemonade Change"""

PROBLEM = dict(
    num=860,
    slug='lemonade-change',
    title='Lemonade Change',
    diff='Easy',
    topic='Greedy',
    spec=r"""
A lemonade costs $5. Customers pay in order with a $5, $10 or $20 bill, and you start without change. Return whether every customer can get the correct change.

**Example**
```
[5,5,5,10,20]  → true
[5,5,10,10,20] → false
```

**Constraints**
* `1 <= bills.length <= 10^5`
""",
    test=r"""
static LemonadeChange solution;

TEST(examples) {
    expectTrue(solution.lemonadeChange({5, 5, 5, 10, 20}));
    expectFalse(solution.lemonadeChange({5, 5, 10, 10, 20}));
    expectFalse(solution.lemonadeChange({10}));
    expectTrue(solution.lemonadeChange({5, 5, 5, 20}));
}
""",
    versions=[
        dict(
            name='Try both kinds of change',
            idea='For a twenty, test both ways to give change and see whether one of them works to the end.',
            approach=r"""
**Recursion.** Without the greedy insight, branch on every twenty: a ten and a five, or three fives.

* Time: **O(2^n)** — two choices per twenty.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class LemonadeChange {
public:
    bool lemonadeChange(const std::vector<int>& bills) { return serve(bills, 0, 0, 0); }

private:
    bool serve(const std::vector<int>& bills, int i, int fives, int tens) {
        if (fives < 0 || tens < 0) return false;
        if (i == std::ssize(bills)) return true;
        if (bills[i] == 5) return serve(bills, i + 1, fives + 1, tens);
        if (bills[i] == 10) return serve(bills, i + 1, fives - 1, tens + 1);
        return serve(bills, i + 1, fives - 1, tens - 1) || serve(bills, i + 1, fives - 3, tens);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  A.step('Branch at every twenty.', A.arr('bills', a)); const g = (i, f, t, say) => { const bad = f < 0 || t < 0; A.step(bad ? `${say}: not possible.` : i === a.length ? `${say}. All customers are served.` : `${say}.`, A.arr('bills', a, { hl: { ...(i ? { [i - 1]: bad ? 'bad' : 'ok' } : {}) } }), A.vars({ fives: Math.max(f, 0), tens: Math.max(t, 0) })); if (bad) return false; if (i === a.length) return true; if (a[i] === 5) return g(i + 1, f + 1, t, 'Keep a five'); if (a[i] === 10) return g(i + 1, f - 1, t + 1, 'Take a ten, return a five'); return g(i + 1, f - 3, t, 'Return three fives') || g(i + 1, f - 1, t - 1, 'Return a ten and a five'); }; const r = g(0, 0, 0, 'Empty till'); A.step(r ? 'One way works.' : 'No way works.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Only one choice works', '[5,5,5,5,10,20,10,10]', () => run([5, 5, 5, 5, 10, 20, 10, 10]));
""",
        ),
        dict(
            name='Keep the fives',
            idea='Give a ten back whenever possible, because fives are useful for every kind of change.',
            approach=r"""
**Count fives and tens.** A ten needs a five back. A twenty needs 15 back: a ten and a five, or three fives. Prefer the ten: it can only be used for a twenty, while fives are needed for everything.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
""",
            code=r"""
class LemonadeChange {
public:
    bool lemonadeChange(const std::vector<int>& bills) {
        int fives = 0, tens = 0;
        for (int b : bills) {
            if (b == 5) ++fives;
            else if (b == 10) {
                ++tens;
                --fives;
            } else if (tens > 0) {
                --tens;
                --fives;
            } else fives -= 3;
            if (fives < 0) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(a) {
  let f = 0, t = 0; A.step('Start with an empty till.', A.arr('bills', a), A.vars({ fives: f, tens: t })); for (let i = 0; i < a.length; i++) { let s; if (a[i] === 5) { f++; s = 'no change needed'; } else if (a[i] === 10) { t++; f--; s = 'give back a five'; } else if (t) { t--; f--; s = 'give back a ten and a five'; } else { f -= 3; s = 'no ten, so give back three fives'; } const ok = f >= 0; A.step(`$${a[i]}: ${s}${ok ? '' : ', but there are not enough fives'}.`, A.arr('bills', a, { hl: { [i]: ok ? 'ok' : 'bad' } }), A.vars({ fives: ok ? f : 'missing', tens: t })); if (!ok) { A.step('This customer cannot be served.', A.text('Result', 'false', 'bad')); return; } } A.step('Everyone got the correct change.', A.text('Result', 'true', 'ok'));
}
A.scenario('Change for everyone', '[5,5,5,10,20]', () => run([5, 5, 5, 10, 20]));
A.scenario('Two tens do not help', '[5,5,10,10,20]', () => run([5, 5, 10, 10, 20]));
""",
        ),
    ],
)
