"""726. Number of Atoms"""

PROBLEM = dict(
    num=726,
    slug='number-of-atoms',
    title='Number of Atoms',
    diff='Hard',
    topic='Stack',
    spec=r"""
Count the atoms in a chemical formula with element names (capital letter plus small letters), numbers and nested parentheses. Return the names in alphabetical order, each followed by its count if it is above 1.

**Example**
```
"H2O"           → "H2O"
"Mg(OH)2"       → "H2MgO2"
"K4(ON(SO3)2)2" → "K4N2O14S4"
```

**Constraints**
* `1 <= formula.length <= 1000`
""",
    test=r"""
static NumberOfAtoms solution;

TEST(examples) {
    expectEqual("H2O", solution.countOfAtoms("H2O"));
    expectEqual("H2MgO2", solution.countOfAtoms("Mg(OH)2"));
    expectEqual("K4N2O14S4", solution.countOfAtoms("K4(ON(SO3)2)2"));
    expectEqual("Be32", solution.countOfAtoms("Be32"));
    expectEqual("HO", solution.countOfAtoms("(OH)"));
}
""",
    versions=[
        dict(
            name='Recursive descent',
            idea='Parse a group with a recursive call that returns its counts.',
            approach=r"""
**Grammar.** A formula is a sequence of units; a unit is an element or a group in brackets, followed by an optional number. The call for a group returns a map, whose counts are multiplied and merged into the outer map.

* Time: **O(n²)** — with deep nesting, counts are merged once per level.
* Space: **O(n)** — recursion and maps.
""",
            code=r"""
class NumberOfAtoms {
    std::string formula;
    int at = 0;

public:
    std::string countOfAtoms(const std::string& formula) {
        this->formula = formula;
        at = 0;
        std::string out;
        for (const auto& [name, n] : parse()) out += name + (n > 1 ? std::to_string(n) : "");
        return out;
    }

private:
    std::map<std::string, int> parse() {
        std::map<std::string, int> count;
        while (at < std::ssize(formula) && formula[at] != ')') {
            if (formula[at] == '(') {
                ++at;
                std::map<std::string, int> inner = parse();
                ++at;  // the closing bracket
                int times = number();
                for (const auto& [name, n] : inner) count[name] += n * times;
            } else {
                int from = at++;
                while (at < std::ssize(formula) && std::islower(formula[at])) ++at;
                std::string name = formula.substr(from, at - from);
                count[name] += number();
            }
        }
        return count;
    }

    int number() {
        int n = 0;
        while (at < std::ssize(formula) && std::isdigit(formula[at])) n = 10 * n + formula[at++] - '0';
        return std::max(1, n);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(f) {
  let i = 0; const S = []; const V = (a, b) => [A.chars('formula', f, { range: [a, b - 1] }), S.map((m, k) => A.map(k ? `group at depth ${k}` : 'whole formula', m))]; const num = () => { let n = ''; while (/\d/.test(f[i] || '')) n += f[i++]; return +n || 1; }; A.step('Read from left to right; each bracket starts a new map.', A.chars('formula', f)); const P = () => { const m = {}; S.push(m); while (i < f.length && f[i] !== ')') { const a = i; if (f[i] === '(') { i++; A.step('An opening bracket: start a new group.', V(a, i)); const x = P(); S.pop(); const z = i; i++; const t = num(); for (const k in x) m[k] = (m[k] || 0) + x[k] * t; A.step(`The group ends: multiply by ${t} and add to the outer map.`, V(z, i)); } else { i++; while (/[a-z]/.test(f[i] || '')) i++; const e = f.slice(a, i), t = num(); m[e] = (m[e] || 0) + t; A.step(`${t} × ${e}.`, V(a, i)); } } return m; }; const C = P(); const o = Object.keys(C).sort().map(k => k + (C[k] > 1 ? C[k] : '')).join(''); A.step('Write the elements in alphabetical order.', A.text('Result', o, 'ok'));
}
A.scenario('Nested groups', '"K4(ON(SO3)2)2"', () => run('K4(ON(SO3)2)2'));
""",
        ),
        dict(
            name='Read from right to left',
            idea='Going backwards, the number comes before the element or bracket it belongs to.',
            approach=r"""
**Multiplier stack.** Read from the right. Digits form the next number (1 if there are none). A `)` pushes the current multiplier times this number, a `(` removes it. An element name ends (backwards) with its capital letter; add number times multiplier to its count. A `std::map` keeps the names sorted.

* Time: **O(n log n)** — one pass; map operations on the names.
* Space: **O(n)** — stack and counts.
""",
            code=r"""
class NumberOfAtoms {
public:
    std::string countOfAtoms(const std::string& formula) {
        std::map<std::string, int> count;
        std::stack<int> multipliers;
        multipliers.push(1);
        int number = 0, place = 1, end = std::ssize(formula);
        for (int i = std::ssize(formula) - 1; i >= 0; --i) {
            char c = formula[i];
            if (std::islower(c)) continue;
            if (std::isdigit(c)) {
                number += (c - '0') * place;
                place *= 10;
                end = i;
                continue;
            }
            int times = std::max(1, number) * multipliers.top();
            if (c == ')') multipliers.push(times);
            else if (c == '(') multipliers.pop();
            else count[formula.substr(i, end - i)] += times;
            number = 0;
            place = 1;
            end = i;
        }
        std::string out;
        for (const auto& [name, n] : count) out += name + (n > 1 ? std::to_string(n) : "");
        return out;
    }
};
""",
            trace=r"""
function run(f) {
  const C = {}, M = [1]; let n = 0, p = 1, e = f.length; A.step('Read the formula from right to left.', A.chars('formula', f), A.stack('multipliers', M)); for (let i = f.length - 1; i >= 0; i--) { const c = f[i]; if (/[a-z]/.test(c)) continue; if (/\d/.test(c)) { n += +c * p; p *= 10; e = i; A.step(`Number ${n}.`, A.chars('formula', f, { hl: { [i]: 'cur' } }), A.stack('multipliers', M), A.map('atoms', C)); continue; } const t = Math.max(1, n) * M.at(-1); let s; const h = {}; if (c === ')') { M.push(t); s = `A group begins (backwards): everything inside counts ${t} times.`; h[i] = 'alt'; } else if (c === '(') { M.pop(); s = 'The group ends: remove its multiplier.'; h[i] = 'alt'; } else { const a = f.slice(i, e); C[a] = (C[a] || 0) + t; s = `Element ${a}: add ${Math.max(1, n)} × ${M.at(-1)} = ${t}.`; for (let k = i; k < e; k++) h[k] = 'ok'; } A.step(s, A.chars('formula', f, { hl: h }), A.stack('multipliers', M), A.map('atoms', C)); n = 0; p = 1; e = i; } const o = Object.keys(C).sort().map(k => k + (C[k] > 1 ? C[k] : '')).join(''); A.step('Write the elements in alphabetical order.', A.text('Result', o, 'ok'));
}
A.scenario('One group', '"Mg(OH)2"', () => run('Mg(OH)2'));
A.scenario('Nested groups', '"K4(ON(SO3)2)2"', () => run('K4(ON(SO3)2)2'));
""",
        ),
    ],
)
