"""1249. Minimum Remove to Make Valid Parentheses"""

PROBLEM = dict(
    num=1249,
    slug='minimum-remove-to-make-valid-parentheses',
    title='Minimum Remove to Make Valid Parentheses',
    diff='Medium',
    topic='Stack',
    spec=r"""
Remove the minimum number of parentheses from `s` (letters stay) so that the result is valid. Return any valid result.

**Example**
```
"lee(t(c)o)de)" → "lee(t(c)o)de"
"a)b(c)d"       → "ab(c)d"
"))(("          → ""
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static MinRemoveToMakeValid solution;

static void removes(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.minRemoveToMakeValid(s));
}

TEST(removesTable) {
    removes("lee(t(c)o)de)", "lee(t(c)o)de");
    removes("a)b(c)d", "ab(c)d");
    removes("))((", "");
    removes("(a(b(c)d)", "a(b(c)d)");
    removes("abc", "abc");
    removes("())", "()");
}
""",
    versions=[
        dict(
            name='Stack of open indices',
            idea="Unmatched ')' are found left to right; '(' still open at the end are unmatched too; delete exactly those.",
            approach=r"""
**Mark the unmatched.** Scan left to right with a stack of indices of `'('`. A `')'` with an empty stack has no partner: mark it. Otherwise
pop its partner. Any `'('` left on the stack never closes: mark those. Each marked character must go and removing them suffices, so it is
minimal.

* Time: **O(n)** — one pass and one for the deletion.
* Space: **O(n)** — the stack and the marked positions.
""",
            code=r"""
class MinRemoveToMakeValid {
public:
    std::string minRemoveToMakeValid(const std::string& s) {
        std::vector<bool> remove(s.size());
        std::deque<int> open;
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (c == '(') open.push_front(i);
            else if (c == ')') {
                if (open.empty()) remove[i] = true;
                else open.pop_front();
            }
        }
        for (int i : open) remove[i] = true;
        std::string sb;
        for (int i = 0; i < std::ssize(s); ++i)
            if (!remove[i]) sb += s[i];
        return sb;
    }
};
""",
            trace=r"""
function run(s) {
  const open = [], rm = {};
  A.step("Scan left to right. Remember each '(' until a ')' closes it.", A.chars('s', s), A.stack('open (index)', open));
  [...s].forEach((c, i) => {
    if (c === '(') { open.push(i); A.step(`'(' at ${i}: wait for its partner.`, A.chars('s', s, { hl: { ...rm, [i]: 'cur' } }), A.stack('open (index)', open)); }
    else if (c === ')') { if (!open.length) { rm[i] = 'bad'; A.step(`')' at ${i} has nothing to close: remove it.`, A.chars('s', s, { hl: rm }), A.stack('open (index)', open)); } else { const j = open.pop(); A.step(`')' at ${i} closes '(' at ${j}.`, A.chars('s', s, { hl: { ...rm, [i]: 'ok', [j]: 'ok' } }), A.stack('open (index)', open)); } }
  });
  open.forEach(i => (rm[i] = 'bad'));
  if (open.length) A.step(`'(' at ${open.join(', ')} never closed: remove ${open.length === 1 ? 'it' : 'them'}.`, A.chars('s', s, { hl: rm }));
  const out = [...s].filter((_, i) => !rm[i]).join('');
  A.step(`Result: "${out}".`, A.text('Result', `"${out}"`, 'ok'));
}
A.scenario('Extra close', '"lee(t(c)o)de)"', () => run('lee(t(c)o)de)'));
A.scenario('Extra open', '"(a(b(c)d)"', () => run('(a(b(c)d)'));
""",
        ),
        dict(
            name='Two passes with counters',
            idea='Drop unpaired closing brackets from the left, and unpaired opening ones from the right.',
            approach=r"""
**The same pass twice.** Going to the right, a closing bracket without an earlier partner is dropped. Going back to the left, the roles are swapped: an opening bracket without a later partner is dropped. The first pass builds the text in reverse order, the second one turns it around again, so one method is enough.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the text.
""",
            code=r"""
class MinRemoveToMakeValid {
public:
    std::string minRemoveToMakeValid(const std::string& s) { return pass(pass(s, '(', ')'), ')', '('); }

private:
    std::string pass(const std::string& text, char partner, char bracket) {
        std::string out;
        int open = 0;
        for (char c : text) {
            if (c == bracket && open == 0) continue;
            if (c == partner) ++open;
            if (c == bracket) --open;
            out += c;
        }
        std::reverse(out.begin(), out.end());
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  let t = [...s]; A.step('First from left to right.', A.chars('s', t)); for (const [p, b, w] of [['(', ')', 'opening'], [')', '(', 'closing']]) { let o = 0; const D = {}, I = t.map((_, i) => i); if (p === ')') { I.reverse(); A.step('Now from right to left.', A.chars('text', t)); } for (const i of I) { const c = t[i]; if (c !== p && c !== b) continue; const d = c === b && !o; if (d) D[i] = 'bad'; else o += c === p ? 1 : -1; A.step(d ? `The ${c} at ${i} has no partner: drop it.` : `${c} at ${i}: ${o} ${w} bracket${o === 1 ? '' : 's'} waiting.`, A.chars('text', t, { hl: { ...D, [i]: d ? 'bad' : 'cur' } }), A.vars({ waiting: o })); } t = t.filter((_, i) => !D[i]); } A.step(`"${t.join('')}".`, A.text('Result', `"${t.join('')}"`, 'ok'));
}
A.scenario('Closing bracket too many', '"lee(t(c)o)de)"', () => run('lee(t(c)o)de)'));
A.scenario('Opening bracket too many', '"(a(b(c)d)"', () => run('(a(b(c)d)'));
""",
        ),
    ],
)
