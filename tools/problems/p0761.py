"""761. Special Binary String"""

PROBLEM = dict(
    num=761,
    slug='special-binary-string',
    title='Special Binary String',
    diff='Hard',
    topic='Recursion',
    spec=r"""
A binary string is **special** if it has as many 0s as 1s and every prefix has at least as many 1s as 0s. In one move you may swap two neighbouring non-empty special substrings. Return the largest string
(alphabetically) you can reach.

**Example**
```
"11011000" → "11100100"
"10"       → "10"
```

**Constraints**
* `1 <= s.length <= 50`, `s` is special
""",
    test=r"""
static SpecialBinaryString solution;

TEST(examples) {
    expectEqual("11100100", solution.makeLargestSpecial("11011000"));
    expectEqual("10", solution.makeLargestSpecial("10"));
    expectEqual("110010", solution.makeLargestSpecial("101100"));
    expectEqual("1110010010", solution.makeLargestSpecial("1011011000"));
}
""",
    versions=[
        dict(
            name='Explore all swaps',
            idea='Search every string that can be reached by swaps and keep the largest.',
            approach=r"""
**State search.** Starting from `s`, swap every pair of neighbouring special substrings, collect new strings in a set and continue from them. The largest string found is the answer.

* Time: **O(C(n) · n⁴)** — `C(n)` reachable strings, which grows like 2^n, with all pairs of neighbouring substrings tried in each.
* Space: **O(C(n) · n)** — the set of strings, also growing like 2^n.
""",
            code=r"""
class SpecialBinaryString {
public:
    std::string makeLargestSpecial(const std::string& s) {
        MyHashSet<std::string> seen;
        std::queue<std::string> todo;
        todo.push(s);
        seen.insert(s);
        std::string best = s;
        while (!todo.empty()) {
            std::string t = std::move(todo.front());
            todo.pop();
            if (t.compare(best) > 0) best = t;
            for (int i = 0; i < std::ssize(t); ++i) {
                for (int j = i + 2; j < std::ssize(t); j += 2) {
                    if (!special(t, i, j)) continue;
                    for (int k = j + 2; k <= std::ssize(t); k += 2) {
                        if (!special(t, j, k)) continue;
                        std::string next = t.substr(0, i) + t.substr(j, k - j) + t.substr(i, j - i) + t.substr(k);
                        if (seen.insert(next)) todo.push(next);
                    }
                }
            }
        }
        return best;
    }

private:
    bool special(const std::string& t, int from, int to) {
        int open = 0;
        for (int i = from; i < to; ++i) {
            open += t[i] == '1' ? 1 : -1;
            if (open < 0) return false;
        }
        return open == 0;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(s) {
  const sp = t => { let o = 0; for (const c of t) { o += c === '1' ? 1 : -1; if (o < 0) return false; } return o === 0 && t.length > 0; }; const seen = [s], q = [s]; let best = s; A.step('Collect every string that can be reached.', A.chars('s', s));
  while (q.length) { const t = q.shift(); if (t > best) best = t; const nw = []; for (let i = 0; i < t.length; i++) for (let j = i + 2; j < t.length; j++) for (let k = j + 2; k <= t.length; k++) if (sp(t.slice(i, j)) && sp(t.slice(j, k))) { const n = t.slice(0, i) + t.slice(j, k) + t.slice(i, j) + t.slice(k); if (!seen.includes(n)) { seen.push(n); q.push(n); nw.push(n); } } A.step(`From "${t}": ${nw.length ? `new ${nw.join(', ')}` : 'nothing new'}.`, A.chars('current', t), A.arr('seen', seen, { noIdx: true }), A.vars({ best })); }
  A.step(`Largest: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Swap inside a block', '"11011000"', () => run('11011000'));
A.scenario('Three outer blocks', '"10110010"', () => run('10110010'));
""",
        ),
        dict(
            name='Recursively sort the blocks',
            idea='Read 1 as an opening and 0 as a closing bracket: sort the outer blocks in descending order, after doing the same inside each.',
            approach=r"""
**Balanced brackets.** Cut the string into blocks that cannot be divided further: each starts with 1 and ends with the 0 that balances it. Improve the inside of each block recursively. Neighbouring blocks can be swapped, so they can be put in any order;
descending order gives the largest string.

* Time: **O(n²)** — up to n/2 nesting levels, each copying and comparing O(n) characters.
* Space: **O(n²)** — substrings held along the recursion.
""",
            code=r"""
class SpecialBinaryString {
public:
    std::string makeLargestSpecial(const std::string& s) {
        std::vector<std::string> blocks;
        for (int i = 0, start = 0, open = 0; i < std::ssize(s); ++i) {
            open += s[i] == '1' ? 1 : -1;
            if (open == 0) {
                blocks.push_back("1" + makeLargestSpecial(s.substr(start + 1, i - start - 1)) + "0");
                start = i + 1;
            }
        }
        std::sort(blocks.begin(), blocks.end(), std::greater<>());
        return join(blocks, "");
    }
};
""",
            trace=r"""
function run(s0) {
  A.step('Read 1 as "(" and 0 as ")". The string is a balanced bracket expression.', A.chars('s', s0), A.text('as brackets', s0.replaceAll('1', '(').replaceAll('0', ')')));
  const f = (s, d) => { if (!s) return ''; const b = []; let o = 0, st = 0; const raw = []; for (let i = 0; i < s.length; i++) { o += s[i] === '1' ? 1 : -1; if (!o) { raw.push(s.slice(st, i + 1)); st = i + 1; } } A.step(`Level ${d}: "${s}" splits into ${raw.length} block${raw.length > 1 ? 's' : ''}.`, A.chars('part', s), A.arr('blocks', raw)); raw.forEach(r => b.push('1' + f(r.slice(1, -1), d + 1) + '0')); b.sort().reverse(); A.step(`Level ${d}: with the insides improved, sort the blocks in descending order.`, A.arr('blocks', b), A.text('joined', b.join(''))); return b.join(''); };
  const r = f(s0, 1); A.step(`Largest string: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Swap inside a block', '"11011000"', () => run('11011000'));
A.scenario('Swap outside and inside', '"1011011000"', () => run('1011011000'));
""",
        ),
    ],
)
