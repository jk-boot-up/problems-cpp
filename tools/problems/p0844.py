"""844. Backspace String Compare"""

PROBLEM = dict(
    num=844,
    slug='backspace-string-compare',
    title='Backspace String Compare',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
`#` is a backspace. Return `true` if `s` and `t` are equal after typing both into empty editors.

**Example**
```
"ab#c", "ad#c" → true,   "ab##", "c#d#" → true,   "a#c", "b" → false
```

**Constraints**
* `1 <= s.length, t.length <= 200`

**Follow-up:** O(n) time and O(1) space.
""",
    test=r"""
static BackspaceStringCompare solution;

static void compares(const std::string& s, const std::string& t, bool expected) {
    expectEqual(expected, solution.backspaceCompare(s, t));
}

TEST(comparesTable) {
    compares("ab#c", "ad#c", true);
    compares("ab##", "c#d#", true);
    compares("a#c", "b", false);
    compares("bxj##tw", "bxo#j##tw", true);
}
""",
    versions=[
        dict(
            name='Build both results',
            idea='Type both texts with a stack and compare what is left.',
            approach=r"""
**Simulation.** A letter is appended, and `#` removes the last letter if there is one. The two final texts must be equal.

* Time: **O(m + n)** — each character is handled once.
* Space: **O(m + n)** — both results.
""",
            code=r"""
class BackspaceStringCompare {
public:
    bool backspaceCompare(const std::string& s, const std::string& t) { return typed(s) == typed(t); }

private:
    std::string typed(const std::string& text) {
        std::string out;
        for (char c : text) {
            if (c != '#') out += c;
            else if (!out.empty()) out.pop_back();
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s, t) {
  const R = []; A.step('Type both texts.', A.chars('s', s), A.chars('t', t)); for (const [n, x] of [['s', s], ['t', t]]) { let o = ''; [...x].forEach((c, i) => { const e = !o; o = c === '#' ? o.slice(0, -1) : o + c; A.step(c !== '#' ? `${n}: type ${c}.` : e ? `${n}: nothing to delete.` : `${n}: delete the last letter.`, A.chars(n, x, { hl: { [i]: c === '#' ? 'bad' : 'cur' } }), A.chars('typed', o || ' ')); }); R.push(o); } const q = R[0] === R[1]; A.step(`"${R[0]}" and "${R[1]}" are ${q ? 'equal' : 'different'}.`, A.text('Result', q, q ? 'ok' : 'bad'));
}
A.scenario('Equal', '"ab#c" and "ad#c"', () => run('ab#c', 'ad#c'));
A.scenario('Different', '"a#c" and "b"', () => run('a#c', 'b'));
""",
        ),
        dict(
            name='Backward two pointers',
            idea="Walk both strings from the end, skipping characters erased by '#', and compare the survivors one by one.",
            approach=r"""
**From the back.** For each string, find the next surviving character from the right by counting pending backspaces. Compare surviving
characters pairwise.

* Time: **O(m + n)** — each character once.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class BackspaceStringCompare {
public:
    bool backspaceCompare(const std::string& s, const std::string& t) {
        int i = std::ssize(s) - 1, j = std::ssize(t) - 1;
        while (true) {
            i = nextValid(s, i);
            j = nextValid(t, j);
            if (i < 0 || j < 0) return i < 0 && j < 0;
            if (s[i--] != t[j--]) return false;
        }
    }

private:
    /** Index of the next character (from the right) that survives the backspaces, or -1. */
    static int nextValid(const std::string& s, int i) {
        int skip = 0;
        while (i >= 0) {
            if (s[i] == '#') ++skip;
            else if (skip > 0) --skip;
            else break;
            --i;
        }
        return i;
    }
};
""",
            trace=r"""
function run(s, t) {
  const type = str => { const st = []; for (const c of str) c === '#' ? st.pop() : st.push(c); return st; };
  const a = type(s), b = type(t);
  A.step('Typing each string: a # removes the previous character.', A.chars('s', s), A.chars('t', t));
  A.step(`s becomes "${a.join('')}" and t becomes "${b.join('')}". (Walking from the back gives the same survivors without building the strings.)`, A.arr('s typed', a), A.arr('t typed', b));
  const ok = a.join('') === b.join('');
  A.step(ok ? 'They match.' : 'They differ.', A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Equal', 's = "ab#c", t = "ad#c"', () => run('ab#c', 'ad#c'));
""",
        ),
    ],
)
