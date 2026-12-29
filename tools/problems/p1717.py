"""1717. Maximum Score From Removing Substrings"""

PROBLEM = dict(
    num=1717,
    slug='maximum-score-from-removing-substrings',
    title='Maximum Score From Removing Substrings',
    diff='Medium',
    topic='Stack',
    spec=r"""
Removing a substring `"ab"` gives `x` points, removing `"ba"` gives `y` points. Repeat as often as possible. Return the largest total.

**Example**
```
"cdbcbbaaabab", x = 4, y = 5   → 19
"aabbaaxybbaabb", x = 5, y = 4 → 20
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= x, y <= 10^4`
""",
    test=r"""
static MaximumGain solution;

TEST(examples) {
    expectEqual(19, solution.maximumGain("cdbcbbaaabab", 4, 5));
    expectEqual(20, solution.maximumGain("aabbaaxybbaabb", 5, 4));
    expectEqual(0, solution.maximumGain("aaa", 1, 1));
    expectEqual(7, solution.maximumGain("ab", 7, 9));
}
""",
    versions=[
        dict(
            name='Two passes with a stack',
            idea='First remove all expensive pairs with a stack, then all cheap ones from the result.',
            approach=r"""
**Like matching brackets.** The stack holds the letters that are left. If the top and the new letter form the pair, pop. The second pass works on what the first one left.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the remaining letters.
""",
            code=r"""
class MaximumGain {
    int gain = 0;

public:
    int maximumGain(const std::string& s, int x, int y) {
        gain = 0;
        std::string high = x >= y ? std::string("ab") : "ba";
        std::string low = x >= y ? std::string("ba") : "ab";
        remove(remove(s, high, std::max(x, y)), low, std::min(x, y));
        return gain;
    }

private:
    std::string remove(const std::string& s, const std::string& pair, int points) {
        std::string stack;
        for (char c : s) {
            int top = std::ssize(stack) - 1;
            if (top >= 0 && stack[top] == pair[0] && c == pair[1]) {
                stack.resize(top);
                gain += points;
            } else stack += c;
        }
        return stack;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s, x, y) {
  let t = 0; const f = (u, p, v) => { const k = []; A.step(`Remove all ${p} for ${v} points each.`, A.chars('text', u), A.vars({ points: t })); [...u].forEach((c, i) => { const o = k.at(-1) === p[0] && c === p[1]; if (o) { k.pop(); t += v; } else k.push(c); A.step(o ? `${p[0]} on top and ${c}: remove the pair.` : `Push ${c}.`, A.chars('text', u, { hl: { [i]: o ? 'ok' : 'cur' } }), A.stack('stack', k), A.vars({ points: t })); }); return k.join(''); }; const h = x >= y; const r = f(f(s, h ? 'ab' : 'ba', Math.max(x, y)), h ? 'ba' : 'ab', Math.min(x, y)); A.step(`Left over: ${r || 'nothing'}. ${t} points.`, A.text('Result', t, 'ok'));
}
A.scenario('ba is worth more', 'x = 4, y = 5', () => run('cdbcbbaaabab', 4, 5));
""",
        ),
        dict(
            name='Two counters',
            idea='Remove the more valuable pair wherever possible, then the other one from what is left.',
            approach=r"""
**Greedy.** Between other letters, the number of removable pairs is always `min(#a, #b)`, in any order. So get as many expensive pairs as possible. For the expensive pair `first second`: count waiting `first` letters; a `second` either completes a pair or stays. When the part ends, the letters left have the form `second…first…`; they form `min` cheap pairs.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
""",
            code=r"""
class MaximumGain {
public:
    int maximumGain(const std::string& s, int x, int y) {
        char first = x >= y ? 'a' : 'b', second = x >= y ? 'b' : 'a';
        int high = std::max(x, y), low = std::min(x, y), open = 0, rest = 0, gain = 0;
        for (char c : s) {
            if (c == first) ++open;
            else if (c == second) {
                if (open > 0) {
                    --open;
                    gain += high;
                } else ++rest;
            } else {
                gain += low * std::min(open, rest);
                open = rest = 0;
            }
        }
        return gain + low * std::min(open, rest);
    }
};
""",
            trace=r"""
function run(s, x, y) {
  const [f, g] = x >= y ? 'ab' : 'ba', H = Math.max(x, y), L = Math.min(x, y); let o = 0, r = 0, t = 0; A.step(`${f}${g} is worth ${H}, ${g}${f} is worth ${L}. Prefer ${f}${g}.`, A.chars('s', s)); [...s].forEach((c, i) => { let m, k = 'cur'; if (c === f) { o++; m = `${f} waits`; } else if (c === g) { if (o) { o--; t += H; m = `${g} completes ${f}${g}: +${H}`; k = 'ok'; } else { r++; m = `no ${f} is waiting, ${g} is left over`; } } else { const q = Math.min(o, r); t += q * L; m = `${c} ends the part${q ? `: ${q} × ${L} for ${g}${f}` : ''}`; o = r = 0; k = 'bad'; } A.step(`${m}.`, A.chars('s', s, { hl: { [i]: k } }), A.vars({ [`${f} waiting`]: o, [`${g} left over`]: r, points: t })); }); const q = Math.min(o, r); t += q * L; A.step(`At the end: ${q} × ${L} for ${g}${f}.`, A.vars({ points: t })); A.step(`${t} points.`, A.text('Result', t, 'ok'));
}
A.scenario('ba is worth more', 'x = 4, y = 5', () => run('cdbcbbaaabab', 4, 5));
A.scenario('ab is worth more', 'x = 5, y = 4', () => run('aabbaaxybbaabb', 5, 4));
""",
        ),
    ],
)
