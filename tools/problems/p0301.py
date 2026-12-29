"""301. Remove Invalid Parentheses"""

PROBLEM = dict(
    num=301,
    slug='remove-invalid-parentheses',
    title='Remove Invalid Parentheses',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
Remove the **minimum** number of parentheses to make the string valid. Return every distinct valid result, in any order. Letters stay.

**Example**
```
"()())()"  → ["(())()","()()()"]
"(a)())()" → ["(a())()","(a)()()"]
")("       → [""]
```

**Constraints**
* `1 <= s.length <= 25`; `s` has letters and parentheses, at most 20 parentheses
""",
    test=r"""
static RemoveInvalidParentheses solution;

static std::vector<std::string> sorted(const std::vector<std::string>& l) {
    std::vector<std::string> c = l;
    std::sort(c.begin(), c.end());
    return c;
}

TEST(examples) {
    expectEqual({"(())()", "()()()"}, sorted(solution.removeInvalidParentheses("()())()")));
    expectEqual({"(a())()", "(a)()()"}, sorted(solution.removeInvalidParentheses("(a)())()")));
    expectEqual({""}, solution.removeInvalidParentheses(")("));
    expectEqual({"x"}, solution.removeInvalidParentheses("x("));
    expectEqual({"()"}, solution.removeInvalidParentheses("()"));
    expectEqual({"(())"}, sorted(solution.removeInvalidParentheses("((())")));
}
""",
    versions=[
        dict(
            name='BFS by number of removals',
            idea='Level k of a BFS holds every string with k characters removed; the first level with a valid string is the answer.',
            approach=r"""
**Breadth-first.** Start from `s`. Check every string on the current level; if any are valid, return those. Otherwise build the next level
by deleting one parenthesis from each string, using a `MyHashSet` so each string is generated once.

* Time: **O(2ⁿ · n)** — in the worst case many subsets are explored, each checked in linear time.
* Space: **O(2ⁿ · n)** — the levels and the visited set.
""",
            code=r"""
class RemoveInvalidParentheses {
public:
    std::vector<std::string> removeInvalidParentheses(const std::string& s) {
        MyHashSet<std::string> seen;
        std::vector<std::string> level = {s};
        seen.insert(s);
        while (true) {
            std::vector<std::string> out;
            for (const std::string& t : level)
                if (valid(t)) out.push_back(t);
            if (!out.empty()) return out;
            std::vector<std::string> next;
            for (const std::string& t : level)
                for (int i = 0; i < std::ssize(t); ++i) {
                    char c = t[i];
                    if (c != '(' && c != ')') continue;
                    std::string u = t.substr(0, i) + t.substr(i + 1);
                    if (seen.insert(u)) next.push_back(u);
                }
            level = std::move(next);
        }
    }

private:
    bool valid(const std::string& s) {
        int depth = 0;
        for (char c : s) {
            if (c == '(') ++depth;
            else if (c == ')' && --depth < 0) return false;
        }
        return depth == 0;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function valid(s) { let d = 0; for (const c of s) { if (c === '(') d++; else if (c === ')' && --d < 0) return false; } return d === 0; }
function run(s) {
  const seen = new Set([s]); let level = [s], k = 0;
  A.step('Level 0 is the string itself.', A.arr('level 0', level));
  while (true) {
    const out = level.filter(valid);
    if (out.length) { A.step(`Level ${k} has ${out.length} valid string${out.length > 1 ? 's' : ''}. Stop: ${k} removal${k === 1 ? '' : 's'} is the minimum.`, A.arr(`level ${k}`, level, { hl: Object.fromEntries(level.map((t, i) => [i, valid(t) ? 'ok' : 'dim'])) })); A.step('These are the answers.', A.arr('answers', out)); return; }
    A.step(`No valid string on level ${k}. Delete one more parenthesis from each.`, A.arr(`level ${k}`, level, { hl: Object.fromEntries(level.map((_, i) => [i, 'bad'])) }));
    const next = [];
    level.forEach(t => { for (let i = 0; i < t.length; i++) { if (t[i] !== '(' && t[i] !== ')') continue; const u = t.slice(0, i) + t.slice(i + 1); if (!seen.has(u)) { seen.add(u); next.push(u); } } });
    level = next; k++;
  }
}
A.scenario('Classic', '"()())()"', () => run('()())()'));
""",
        ),
        dict(
            name='DFS with counted removals',
            idea="First count exactly how many '(' and ')' must go, then only explore removals of that many.",
            approach=r"""
**Count, then prune.** One scan finds `open` (unmatched `(`) and `close` (unmatched `)`): exactly the minimum removals. Recurse, removing
one bracket at a time from `start` onward, only while the matching budget lasts. In a run of equal characters, only remove the first:
removing any of them yields the same string, so this avoids duplicate answers. When both budgets are 0, keep the string if it is valid.

* Time: **O(2ⁿ · n)** — subsets of removable brackets, each checked in linear time.
* Space: **O(n²)** — recursion depth times the copied strings.
""",
            code=r"""
class RemoveInvalidParentheses {
public:
    std::vector<std::string> removeInvalidParentheses(const std::string& s) {
        int open = 0, close = 0;
        for (char c : s) {
            if (c == '(') ++open;
            else if (c == ')') {
                if (open > 0) --open;
                else ++close;
            }
        }
        std::vector<std::string> out;
        dfs(s, 0, open, close, out);
        return out;
    }

private:
    void dfs(const std::string& s, int start, int open, int close, std::vector<std::string>& out) {
        if (open == 0 && close == 0) {
            if (valid(s)) out.push_back(s);
            return;
        }
        for (int i = start; i < std::ssize(s); ++i) {
            if (open + close > std::ssize(s) - i) return;
            char c = s[i];
            if (i > start && c == s[i - 1]) continue;
            std::string t = s.substr(0, i) + s.substr(i + 1);
            if (c == '(' && open > 0) dfs(t, i, open - 1, close, out);
            if (c == ')' && close > 0) dfs(t, i, open, close - 1, out);
        }
    }

    bool valid(const std::string& s) {
        int depth = 0;
        for (char c : s) {
            if (c == '(') ++depth;
            else if (c == ')' && --depth < 0) return false;
        }
        return depth == 0;
    }
};
""",
            trace=r"""
function valid(s) { let d = 0; for (const c of s) { if (c === '(') d++; else if (c === ')' && --d < 0) return false; } return d === 0; }
function run(s) {
  let open = 0, close = 0; for (const c of s) { if (c === '(') open++; else if (c === ')') { if (open) open--; else close++; } }
  A.step(`One scan: ${open} unmatched '(' and ${close} unmatched ')'. That is exactly how many must go.`, A.chars('s', s), A.vars({ removeOpen: open, removeClose: close }));
  const out = [];
  (function dfs(t, start, o, c) {
    if (!o && !c) { const ok = valid(t); if (ok) out.push(t); A.step(`Budget used up: "${t}" is ${ok ? 'valid. Keep it.' : 'still invalid. Drop it.'}`, A.chars('candidate', t || ' '), A.arr('answers', out, ok ? { hl: { [out.length - 1]: 'ok' } } : {})); return; }
    for (let i = start; i < t.length; i++) {
      if (o + c > t.length - i) return;
      const ch = t[i]; if (i > start && ch === t[i - 1]) continue;
      if ((ch === '(' && o) || (ch === ')' && c)) {
        A.step(`Remove '${ch}' at index ${i} from "${t}".`, A.chars('candidate', t, { hl: { [i]: 'bad' } }), A.vars({ removeOpen: o, removeClose: c }));
        dfs(t.slice(0, i) + t.slice(i + 1), i, o - (ch === '('), c - (ch === ')'));
      }
    }
  })(s, 0, open, close);
  A.step(`${out.length} distinct answer${out.length === 1 ? '' : 's'}, each with the minimum removals.`, A.arr('answers', out, { hl: Object.fromEntries(out.map((_, i) => [i, 'ok'])) }));
}
A.scenario('Classic', '"()())()"', () => run('()())()'));
A.scenario('Both kinds', '")("', () => run(')('));
""",
        ),
    ],
)
