"""736. Parse Lisp Expression"""

PROBLEM = dict(
    num=736,
    slug='parse-lisp-expression',
    title='Parse Lisp Expression',
    diff='Hard',
    topic='Recursion',
    spec=r"""
Evaluate an expression: an integer; a variable (starts with a lowercase letter); `(add e1 e2)`; `(mult e1 e2)`; or `(let v1 e1 v2 e2 … e)`, which assigns the variables one after another and returns `e`. A variable has the value from the innermost scope.

**Example**
```
"(let x 2 (mult x (let x 3 y 4 (add x y))))" → 14
"(let x 3 x 2 x)"                            → 2
"(let x 1 y 2 x (add x y) (add x y))"        → 5
```

**Constraints**
* `1 <= expression.length <= 2000`; all results fit into an `int`
""",
    test=r"""
static LispExpression solution;

TEST(examples) {
    expectEqual(14, solution.evaluate("(let x 2 (mult x (let x 3 y 4 (add x y))))"));
    expectEqual(2, solution.evaluate("(let x 3 x 2 x)"));
    expectEqual(5, solution.evaluate("(let x 1 y 2 x (add x y) (add x y))"));
    expectEqual(6, solution.evaluate("(let x 2 (add (let x 3 (let x 4 x)) x))"));
    expectEqual(4, solution.evaluate("(let a1 3 b2 (add a1 1) b2)"));
    expectEqual(-12, solution.evaluate("(mult 3 -4)"));
}
""",
    versions=[
        dict(
            name='Cut into parts with a chain of scopes',
            idea='Split each expression into its parts and evaluate them with a scope that knows its parent.',
            approach=r"""
**Closer to the definition.** A scope is a map with a pointer to the outer scope; a lookup goes outwards until the name is found. Nothing has to be removed. But each nested expression is copied and split again on every level.

* Time: **O(n · d)** — `d` is the nesting depth; O(n²) at worst.
* Space: **O(n · d)** — the copied parts on the recursion stack.
""",
            code=r"""
class LispExpression {
    struct Scope {
        MyHashMap<std::string, int> values;
        const Scope* outer = nullptr;

        int get(const std::string& name) const {
            return values.contains(name) || outer == nullptr ? values.at(name) : outer->get(name);
        }
    };

public:
    int evaluate(const std::string& expression) { return evaluate(expression, Scope{}); }

private:
    int evaluate(const std::string& e, const Scope& scope) {
        if (e[0] != '(') return std::isalpha(e[0]) ? scope.get(e) : std::stoi(e);
        std::vector<std::string> parts = tokens(e.substr(1, e.size() - 2));
        if (parts[0] != "let") {
            int a = evaluate(parts[1], scope), b = evaluate(parts[2], scope);
            return parts[0] == "add" ? a + b : a * b;
        }
        Scope inner{{}, &scope};
        for (int i = 1; i + 1 < std::ssize(parts); i += 2) inner.values[parts[i]] = evaluate(parts[i + 1], inner);
        return evaluate(parts.back(), inner);
    }

    /** Splits at the spaces that are not inside brackets. */
    std::vector<std::string> tokens(const std::string& s) {
        std::vector<std::string> parts;
        int depth = 0, from = 0;
        for (int i = 0; i <= std::ssize(s); ++i) {
            if (i == std::ssize(s) || (s[i] == ' ' && depth == 0)) {
                parts.push_back(s.substr(from, i - from));
                from = i + 1;
            } else if (s[i] == '(') {
                ++depth;
            } else if (s[i] == ')') {
                --depth;
            }
        }
        return parts;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  const sp = t => { const o = []; let d = 0, c = ''; for (const x of t) { if (x === ' ' && !d) { o.push(c); c = ''; continue; } if (x === '(') d++; if (x === ')') d--; c += x; } o.push(c); return o; }; const C = []; const V = (P, h) => [A.arr('parts', P, { noIdx: true, hl: h }), A.stack('scopes', C.map(m => Object.entries(m).map(([k, v]) => `${k} = ${v}`).join(', ') || 'empty'))]; A.step('Split the expression into its parts.', A.text('expression', s)); const f = e => { if (e[0] !== '(') { if (!/[a-z]/.test(e[0])) return +e; for (let i = C.length - 1; ; i--) if (e in C[i]) return C[i][e]; } const P = sp(e.slice(1, -1)); if (P[0] !== 'let') { const a = f(P[1]), b = f(P[2]), r = P[0] === 'add' ? a + b : a * b; A.step(`${P[0]}: ${a} and ${b} give ${r}.`, V(P, { 0: 'ok' })); return r; } C.push({}); A.step('A new scope for this let.', V(P, { 0: 'cur' })); for (let i = 1; i + 1 < P.length; i += 2) { const v = f(P[i + 1]); C.at(-1)[P[i]] = v; A.step(`${P[i]} = ${v} in this scope.`, V(P, { [i]: 'cur', [i + 1]: 'cur' })); } const r = f(P.at(-1)); A.step(`The last part gives ${r}.`, V(P, { [P.length - 1]: 'ok' })); C.pop(); return r; }; const r = f(s); A.step(`Value: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Inner scope hides x', 'nested let', () => run('(let x 2 (mult x (let x 3 y 4 (add x y))))'));
""",
        ),
        dict(
            name='One stack of values per variable',
            idea='Read the text once; a let pushes new values and removes them at its end.',
            approach=r"""
**Recursive descent.** A cursor moves through the text; each kind of expression has its own rule. Every variable has a stack of values, the top is the current one. When a `let` ends, the values it pushed are popped, so the outer values are visible again. In a `let`, a name directly before `)` is the final expression, otherwise it is assigned.

* Time: **O(n)** — each character is read a constant number of times.
* Space: **O(n)** — recursion and value stacks.
""",
            code=r"""
class LispExpression {
    std::string s;
    int at = 0;
    MyHashMap<std::string, std::deque<int>> values;

public:
    int evaluate(const std::string& expression) {
        s = expression;
        at = 0;
        values = {};
        return read();
    }

private:
    int read() {
        if (s[at] != '(') {
            std::string t = token();
            return std::isalpha(t[0]) ? values.at(t).front() : std::stoi(t);
        }
        ++at;
        std::string operation = token();
        int result;
        if (operation == "let") result = let();
        else {
            ++at;
            int a = read();
            ++at;
            int b = read();
            result = (operation == "add") ? a + b : a * b;
        }
        ++at;  // closing parenthesis
        return result;
    }

    int let() {
        std::vector<std::string> assigned;
        int result;
        while (true) {
            ++at;
            if (!std::isalpha(s[at])) {
                result = read();
                break;
            }
            std::string name = token();
            if (s[at] == ')') {
                result = values.at(name).front();
                break;
            }
            ++at;
            int value = read();
            values[name].push_front(value);
            assigned.push_back(std::move(name));
        }
        for (const std::string& name : assigned) values.at(name).pop_front();
        return result;
    }

    std::string token() {
        int from = at;
        while (at < std::ssize(s) && s[at] != ' ' && s[at] != ')') ++at;
        return s.substr(from, at - from);
    }
};
""",
            trace=r"""
function run(s) {
  const T = s.match(/[()]|[^\s()]+/g), M = {}; let p = 0; const V = (i, j) => [A.arr('expression', T, { noIdx: true, range: [i, j], hl: { [p]: 'cur' } }), A.map('values (last one counts)', Object.fromEntries(Object.entries(M).filter(e => e[1].length).map(([k, v]) => [k, v.join(' ')])))]; A.step('Read the expression from left to right.', V(0, T.length - 1)); const L = t => /^[a-z]/.test(t); const f = () => { const b = p; if (T[p] !== '(') { const t = T[p++]; return L(t) ? M[t].at(-1) : +t; } p++; const o = T[p++]; let r; if (o === 'let') { A.step('A let opens a new scope.', V(b, p - 1)); const N = []; for (;;) { if (!L(T[p]) || T[p + 1] === ')') { r = f(); break; } const n = T[p++], v = f(); (M[n] ??= []).push(v); N.push(n); A.step(`Assign ${n} = ${v}.`, V(b, p - 1)); } N.forEach(n => M[n].pop()); A.step(`The let returns ${r} and removes ${[...new Set(N)].join(', ') || 'nothing'}.`, V(b, p)); } else { const x = f(), y = f(); r = o === 'add' ? x + y : x * y; A.step(`${x} ${o === 'add' ? '+' : '·'} ${y} = ${r}.`, V(b, p)); } p++; return r; }; const r = f(); A.step(`Value: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Inner scope hides x', 'nested let', () => run('(let x 2 (mult x (let x 3 y 4 (add x y))))'));
A.scenario('Assignment uses earlier values', 'single let', () => run('(let x 1 y 2 x (add x y) (add x y))'));
""",
        ),
    ],
)
