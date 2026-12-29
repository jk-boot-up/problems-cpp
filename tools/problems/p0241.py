"""241. Different Ways to Add Parentheses"""

PROBLEM = dict(
    num=241,
    slug='different-ways-to-add-parentheses',
    title='Different Ways to Add Parentheses',
    diff='Medium',
    topic='Divide & Conquer',
    spec=r"""
An expression consists of numbers and the operators `+`, `-`, `*`. Return the results of all possible ways to set parentheses, in any order.

**Example**
```
"2-1-1"   → [0,2]
"2*3-4*5" → [-34,-14,-10,-10,10]
```

**Constraints**
* up to `20` characters
""",
    test=r"""
static WaysToCompute solution;

static std::vector<int> sorted(const std::string& expression) {
    std::vector<int> out = solution.diffWaysToCompute(expression);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({0, 2}, sorted("2-1-1"));
    expectEqual({-34, -14, -10, -10, 10}, sorted("2*3-4*5"));
    expectEqual({11}, sorted("11"));
}
""",
    versions=[
        dict(
            name='Cut the text at every operator',
            idea='Solve the text on both sides of each operator recursively.',
            approach=r"""
**Straight recursion.** A text without an operator is a number. The same parts are evaluated several times; storing them by text would avoid this.

* Time: **O(4^n)** — repeated parts included.
* Space: **O(4^n / √n)** — the results.
""",
            code=r"""
class WaysToCompute {
public:
    std::vector<int> diffWaysToCompute(const std::string& expression) {
        std::vector<int> out;
        for (int i = 0; i < std::ssize(expression); ++i) {
            char op = expression[i];
            if (std::isdigit(op)) continue;
            for (int a : diffWaysToCompute(expression.substr(0, i)))
                for (int b : diffWaysToCompute(expression.substr(i + 1)))
                    out.push_back(op == '+' ? a + b : op == '-' ? a - b : a * b);
        }
        if (out.empty()) out.push_back(std::stoi(expression));
        return out;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(e) {
  const K = []; A.step('Every operator is the last one once.', A.chars('expression', e)); const f = s => { const R = []; K.push(s); [...s].forEach((c, i) => { if (/\d/.test(c)) return; const L = f(s.slice(0, i)), Q = f(s.slice(i + 1)), B = []; for (const a of L) for (const b of Q) B.push(c === '+' ? a + b : c === '-' ? a - b : a * b); R.push(...B); A.step(`${s}: (${L.join(' or ')}) ${c} (${Q.join(' or ')}) = ${B.join(', ')}.`, A.chars('text', s, { hl: { [i]: 'cur' } }), A.stack('open calls', K), A.arr('results of this text', R, { noIdx: true })); }); K.pop(); return R.length ? R : [+s]; }; const r = f(e); A.step(`${r.length} results.`, A.arr('Result', r, { noIdx: true }));
}
A.scenario('Four numbers', '"2*3-4*5"', () => run('2*3-4*5'));
""",
        ),
        dict(
            name='Results of every part',
            idea='Any operator can be the last one; combine all results of its left and right side.',
            approach=r"""
**Interval DP.** Separate numbers and operators. `ways[i][j]` holds all results of the numbers `i … j`. For each operator between them as the last one, combine every left result with every right one. Short intervals come first, so each is computed only once.

* Time: **O(4^n / √n)** — `n` operators: the number of results is a Catalan number.
* Space: **O(4^n / √n)** — the stored results.
""",
            code=r"""
class WaysToCompute {
public:
    std::vector<int> diffWaysToCompute(const std::string& expression) {
        std::vector<int> numbers;
        std::string operators;
        for (int i = 0; i < std::ssize(expression);) {
            int number = 0;
            while (i < std::ssize(expression) && std::isdigit(expression[i])) {
                number = number * 10 + (expression[i++] - '0');
            }
            numbers.push_back(number);
            if (i < std::ssize(expression)) operators += expression[i++];
        }
        int n = std::ssize(numbers);
        std::vector<std::vector<std::vector<int>>> ways(n, std::vector<std::vector<int>>(n));
        for (int i = 0; i < n; ++i) ways[i][i].push_back(numbers[i]);
        for (int width = 1; width < n; ++width) {
            for (int i = 0; i + width < n; ++i) {
                for (int k = i; k < i + width; ++k) {
                    for (int a : ways[i][k]) {
                        for (int b : ways[k + 1][i + width]) {
                            char op = operators[k];
                            ways[i][i + width].push_back(op == '+' ? a + b : op == '-' ? a - b : a * b);
                        }
                    }
                }
            }
        }
        return ways[0][n - 1];
    }
};
""",
            trace=r"""
function run(e) {
  const N = e.split(/[-+*]/).map(Number), O = e.replace(/[0-9]/g, ''), n = N.length, W = N.map((x, i) => N.map((_, j) => (i === j ? [x] : []))), S = () => W.map(r => r.map(x => x.join(' '))); A.step('Each number alone has one result.', A.chars('expression', e), A.grid('results from number i to j', S())); for (let w = 1; w < n; w++) for (let i = 0; i + w < n; i++) { const j = i + w; for (let k = i; k < j; k++) { const B = []; for (const a of W[i][k]) for (const b of W[k + 1][j]) { const v = O[k] === '+' ? a + b : O[k] === '-' ? a - b : a * b; W[i][j].push(v); B.push(v); } A.step(`Numbers ${i} to ${j}, last operator ${O[k]} after number ${k}: ${B.join(', ')}.`, A.grid('results from number i to j', S(), { hl: { [`${i},${j}`]: 'ok', [`${i},${k}`]: 'alt', [`${k + 1},${j}`]: 'alt' } })); } } A.step(`${W[0][n - 1].length} results.`, A.arr('Result', W[0][n - 1], { noIdx: true }));
}
A.scenario('Four numbers', '"2*3-4*5"', () => run('2*3-4*5'));
A.scenario('Three numbers', '"2-1-1"', () => run('2-1-1'));
""",
        ),
    ],
)
