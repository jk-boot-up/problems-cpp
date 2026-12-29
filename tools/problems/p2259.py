"""2259. Remove Digit From Number to Maximize Result"""

PROBLEM = dict(
    num=2259,
    slug='remove-digit-from-number-to-maximize-result',
    title='Remove Digit From Number to Maximize Result',
    diff='Easy',
    topic='Greedy',
    spec=r"""
Remove exactly one occurrence of `digit` from `number` so that the result is as large as possible.

**Example**
```
"123", '3'  → "12"
"1231", '1' → "231"
"551", '5'  → "51"
```

**Constraints**
* `2 <= number.length <= 100`, digits 1 to 9
""",
    test=r"""
static RemoveDigit solution;

TEST(examples) {
    expectEqual("12", solution.removeDigit("123", '3'));
    expectEqual("231", solution.removeDigit("1231", '1'));
    expectEqual("51", solution.removeDigit("551", '5'));
    expectEqual("7353", solution.removeDigit("73535", '5'));
}
""",
    versions=[
        dict(
            name='Try all removals',
            idea='Build each possible result and keep the largest.',
            approach=r"""
**Brute force.** All candidates have equal length, so comparing texts is the same as comparing numbers.

* Time: **O(n²)** — up to `n` candidates of length `n`.
* Space: **O(n)** — the candidates.
""",
            code=r"""
class RemoveDigit {
public:
    std::string removeDigit(const std::string& number, char digit) {
        std::string best = "";
        for (int i = 0; i < std::ssize(number); ++i) {
            if (number[i] != digit) continue;
            std::string candidate = number.substr(0, i) + number.substr(i + 1);
            if (candidate.compare(best) > 0) best = candidate;
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, d) {
  let b = ''; A.step(`Remove each ${d} once.`, A.chars('number', s)); [...s].forEach((c, i) => { if (c !== d) return; const t = s.slice(0, i) + s.slice(i + 1), o = t > b; if (o) b = t; A.step(`Without index ${i}: ${t}${o ? ', the best so far' : ''}.`, A.chars('number', s, { hl: { [i]: 'bad' } }), A.vars({ candidate: t, best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three candidates', '"53525", digit 5', () => run('53525', '5'));
""",
        ),
        dict(
            name='First smaller neighbour',
            idea='Removing the digit helps most at the first place where a larger digit follows.',
            approach=r"""
**Compare with the next digit.** All results have the same length, so the first difference decides. After the removal, the next digit moves to this place. If it is larger, the result improves, and earlier is better. If this never happens, each removal makes the number smaller at some place, so take the last occurrence.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
""",
            code=r"""
class RemoveDigit {
public:
    std::string removeDigit(const std::string& number, char digit) {
        int cut = -1;
        for (int i = 0; i < std::ssize(number); ++i) {
            if (number[i] != digit) continue;
            cut = i;
            if (i + 1 < std::ssize(number) && number[i + 1] > digit) break;
        }
        return number.substr(0, cut) + number.substr(cut + 1);
    }
};
""",
            trace=r"""
function run(s, d) {
  let c = -1; const n = s.length; A.step(`Which ${d} should go?`, A.chars('number', s, { hl: Object.fromEntries([...s].flatMap((x, i) => (x === d ? [[i, 'sel']] : []))) })); for (let i = 0; i < n; i++) { if (s[i] !== d) continue; c = i; const b = i + 1 < n && s[i + 1] > d; A.step(i + 1 < n ? `Index ${i}: the next digit ${s[i + 1]} is ${b ? 'larger, remove here' : `not larger than ${d}`}.` : `Index ${i}: the last digit, nothing follows.`, A.chars('number', s, { hl: { [i]: 'cur', [i + 1]: b ? 'ok' : 'bad' } })); if (b) break; } const r = s.slice(0, c) + s.slice(c + 1); A.step(`Remove index ${c}.`, A.chars('number', s, { hl: { [c]: 'bad' } }), A.chars('result', r)); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('A larger digit follows', '"53525", digit 5', () => run('53525', '5'));
A.scenario('Early improvement', '"1231", digit 1', () => run('1231', '1'));
""",
        ),
    ],
)
