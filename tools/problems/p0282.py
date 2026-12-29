"""282. Expression Add Operators"""

PROBLEM = dict(
    num=282,
    slug='expression-add-operators',
    title='Expression Add Operators',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
Given a digit string `num` and an integer `target`, insert `+`, `-` or `*` between digits (or nothing, to join digits into one number) and
return every expression that evaluates to `target`. Numbers must not have leading zeros (`"05"` is not allowed, `"0"` is).

**Example**
```
num = "123", target = 6   → ["1*2*3","1+2+3"]
num = "232", target = 8   → ["2*3+2","2+3*2"]
num = "105", target = 5   → ["1*0+5","10-5"]
num = "3456237490", target = 9191 → []
```

**Constraints**
* `1 <= num.length <= 10`, `-2^31 <= target <= 2^31 - 1`
""",
    test=r"""
static ExpressionAddOperators solution;

static std::vector<std::string> sorted(const std::vector<std::string>& l) {
    std::vector<std::string> c = l;
    std::sort(c.begin(), c.end());
    return c;
}

TEST(examples) {
    expectEqual({"1*2*3", "1+2+3"}, sorted(solution.addOperators("123", 6)));
    expectEqual({"2*3+2", "2+3*2"}, sorted(solution.addOperators("232", 8)));
    expectEqual({"1*0+5", "10-5"}, sorted(solution.addOperators("105", 5)));
    expectEqual({"0*0", "0+0", "0-0"}, sorted(solution.addOperators("00", 0)));
    expectEqual({}, solution.addOperators("3456237490", 9191));
}

TEST(bigNumberWithoutOverflow) { expectEqual({"2147483647"}, solution.addOperators("2147483647", INT_MAX)); }
""",
    versions=[
        dict(
            name='Build and evaluate all expressions',
            idea='Create every expression first and compute its value afterwards.',
            approach=r"""
**Brute force.** In each gap, there are four choices: nothing, `+`, `-` or `*`. The evaluation goes through the finished text and multiplies before adding. It repeats the work for equal beginnings.

* Time: **O(4ⁿ · n)** — all expressions, each evaluated completely.
* Space: **O(n)** — one expression, besides the result.
""",
            code=r"""
class ExpressionAddOperators {
public:
    std::vector<std::string> addOperators(const std::string& num, int target) {
        std::vector<std::string> out;
        std::string text = num.substr(0, 1);
        build(num, 1, text, target, out);
        return out;
    }

private:
    void build(const std::string& num, int i, std::string& text, int target, std::vector<std::string>& out) {
        if (i == std::ssize(num)) {
            if (hits(text, target)) out.push_back(text);
            return;
        }
        int length = std::ssize(text);
        for (const std::string& op : std::vector<std::string>{"", "+", "-", "*"}) {
            text += op;
            text += num[i];
            build(num, i + 1, text, target, out);
            text.resize(length);
        }
    }

    bool hits(const std::string& text, int target) {
        long long sum = 0, product = 1;
        char before = '+';
        for (int i = 0; i < std::ssize(text); ++i) {
            int start = i;
            long long number = 0;
            while (i < std::ssize(text) && std::isdigit(text[i])) number = 10 * number + text[i++] - '0';
            if (i - start > 1 && text[start] == '0') return false;
            if (before == '*') product *= number;
            else {
                if (start > 0) sum += product;
                product = before == '+' ? number : -number;
            }
            if (i < std::ssize(text)) before = text[i];
        }
        return sum + product == target;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s, t) {
  const O = []; let k = 0; A.step(`Fill the ${s.length - 1} gap${s.length === 2 ? '' : 's'} in all ways.`, A.chars('num', s)); const f = (i, x) => { if (i === s.length) { k++; const z = x.split(/[-+*]/).some(p => p.length > 1 && p[0] === '0'); const v = z ? null : Function(`return ${x}`)(); const o = v === t; if (o) O.push(x); A.step(z ? `${x}: a number begins with 0, not allowed.` : `${x} = ${v}${o ? ', a hit' : ''}.`, A.text('expression', x, o ? 'ok' : 'bad'), A.arr('found', O, { noIdx: true }), A.vars({ tested: k })); return; } for (const o of ['', '+', '-', '*']) f(i + 1, x + o + s[i]); }; f(1, s[0]); A.step(`${O.length} expression${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two hits', '"123", target 6', () => run('123', 6));
A.scenario('Zero inside', '"105", target 5', () => run('105', 5));
""",
        ),
        dict(
            name='Backtracking with the last operand',
            idea='Backtrack over where numbers end and which operator joins them; remember the last term so * can undo it.',
            approach=r"""
**Track the last term.** Choose the next number `cur = num[pos..i]`, then try each operator. For `+` and `-` the value changes by `±cur` and
the last term becomes `±cur`. For `*`, multiplication binds tighter, so undo the last term and apply it multiplied:
`value - last + last * cur`, with the new last term `last * cur`. Stop extending a number that starts with `0`. Use `long long`.

* Time: **O(4ⁿ · n)** — up to 4 choices between digits, and building each expression.
* Space: **O(n)** — recursion depth and the expression buffer.
""",
            code=r"""
class ExpressionAddOperators {
public:
    std::vector<std::string> addOperators(const std::string& num, int target) {
        std::vector<std::string> out;
        dfs(num, target, 0, 0, 0, std::string(), out);
        return out;
    }

private:
    void dfs(const std::string& num, long long target, int pos, long long value, long long last, std::string expr,
             std::vector<std::string>& out) {
        if (pos == std::ssize(num)) {
            if (value == target) out.push_back(expr);
            return;
        }
        int len = std::ssize(expr);
        for (int i = pos; i < std::ssize(num); ++i) {
            if (i > pos && num[pos] == '0') break;
            long long cur = std::stoll(num.substr(pos, i + 1 - pos));
            if (pos == 0) {
                dfs(num, target, i + 1, cur, cur, expr += std::to_string(cur), out);
                expr.resize(len);
                continue;
            }
            dfs(num, target, i + 1, value + cur, cur, (expr += '+') += std::to_string(cur), out);
            expr.resize(len);
            dfs(num, target, i + 1, value - cur, -cur, (expr += '-') += std::to_string(cur), out);
            expr.resize(len);
            dfs(num, target, i + 1, value - last + last * cur, last * cur, (expr += '*') += std::to_string(cur), out);
            expr.resize(len);
        }
    }
};
""",
            trace=r"""
function run(num, target) {
  const out = []; let tried = 0;
  A.step(`Place +, −, × or nothing between the digits of "${num}" to reach ${target}. 'last' is the most recent term, so × can replace it.`, A.chars('digits', num), A.vars({ target }));
  (function dfs(pos, value, last, expr) {
    if (pos === num.length) {
      tried++;
      const ok = value === target; if (ok) out.push(expr);
      if (ok || tried <= 6) A.step(`${expr} = ${value}${ok ? ` hits the target. Record it.` : ', not the target.'}`, A.text('Expression', expr, ok ? 'ok' : 'bad'), A.vars({ value, last }), A.arr('found', out, ok ? { hl: { [out.length - 1]: 'ok' } } : {}));
      return;
    }
    for (let i = pos; i < num.length; i++) {
      if (i > pos && num[pos] === '0') break;
      const cur = +num.slice(pos, i + 1);
      if (pos === 0) { dfs(i + 1, cur, cur, String(cur)); continue; }
      dfs(i + 1, value + cur, cur, `${expr}+${cur}`);
      dfs(i + 1, value - cur, -cur, `${expr}-${cur}`);
      dfs(i + 1, value - last + last * cur, last * cur, `${expr}*${cur}`);
    }
  })(0, 0, 0, '');
  A.step(`Checked ${tried} complete expressions; ${out.length} reach ${target}.`, A.arr('found', out, { hl: Object.fromEntries(out.map((_, i) => [i, 'ok'])) }));
}
A.scenario('Two answers', '"123", target 6', () => run('123', 6));
A.scenario('Zero digit', '"105", target 5', () => run('105', 5));
""",
        ),
    ],
)
