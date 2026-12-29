"""1415. The k-th Lexicographical String of All Happy Strings of Length n"""

PROBLEM = dict(
    num=1415,
    slug='the-k-th-lexicographical-string-of-all-happy-strings-of-length-n',
    title='The k-th Lexicographical String of All Happy Strings of Length n',
    diff='Medium',
    topic='Math',
    spec=r"""
A happy string consists only of `a`, `b`, `c` and never has two equal neighbours. Return the `k`-th one of length `n` in lexicographic order, or `""` if there are fewer.

**Example**
```
n = 1, k = 3 → "c"
n = 1, k = 4 → ""
n = 3, k = 9 → "cab"
```

**Constraints**
* `1 <= n <= 10`, `1 <= k <= 100`
""",
    test=r"""
static HappyString solution;

TEST(examples) {
    expectEqual("c", solution.getHappyString(1, 3));
    expectEqual("", solution.getHappyString(1, 4));
    expectEqual("cab", solution.getHappyString(3, 9));
    expectEqual("abab", solution.getHappyString(4, 1));
}
""",
    versions=[
        dict(
            name='Build them in order',
            idea='Create the strings in lexicographic order and count down.',
            approach=r"""
**Backtracking.** Trying `a`, `b`, `c` in this order produces the strings sorted. Stop at the `k`-th complete one.

* Time: **O(n · 2^n)** — at most all happy strings.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class HappyString {
    int left = 0;

public:
    std::string getHappyString(int n, int k) {
        left = k;
        std::string out;
        return build(out, n) ? out : "";
    }

private:
    bool build(std::string& out, int n) {
        if (std::ssize(out) == n) return --left == 0;
        for (char c = 'a'; c <= 'c'; ++c) {
            if (!out.empty() && out.back() == c) continue;
            out += c;
            if (build(out, n)) return true;
            out.pop_back();
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n, k) {
  let l = k, r = ''; const D = []; A.step(`Count ${k} strings.`, A.vars({ left: l })); const f = s => { if (s.length === n) { l--; D.push(s); A.step(`${s}${l ? `, ${l} to go` : ' is the one'}.`, A.arr('strings', D, { hl: { [D.length - 1]: l ? 'cur' : 'ok' } }), A.vars({ left: l })); if (!l) { r = s; return true; } return false; } for (const c of 'abc') if (c !== s.at(-1) && f(s + c)) return true; return false; }; f(''); A.step(r ? `${r}.` : 'There are too few strings.', A.text('Result', r || '""', r ? 'ok' : 'bad'));
}
A.scenario('Three letters', 'n = 3, k = 9', () => run(3, 9));
A.scenario('Too few strings', 'n = 2, k = 7', () => run(2, 7));
""",
        ),
        dict(
            name='Compute each letter',
            idea='Below every first letter there are equally many strings, so division finds each letter directly.',
            approach=r"""
**Blocks of equal size.** The first letter has three choices, all others two. So there are `3 · 2^(n-1)` strings, and each first letter begins a block of `2^(n-1)`. Inside a block, the binary digits of the rest of `k` say at each place whether to take the smaller or the larger allowed letter.

* Time: **O(n)** — one step per letter.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class HappyString {
public:
    std::string getHappyString(int n, int k) {
        int block = 1 << (n - 1);
        --k;
        if (k >= 3 * block) return "";
        char last = static_cast<char>('a' + k / block);
        std::string out = std::string() += last;
        while (std::ssize(out) < n) {
            k %= block;
            block /= 2;
            char smaller = last == 'a' ? 'b' : 'a', larger = last == 'c' ? 'b' : 'c';
            last = k < block ? smaller : larger;
            out += last;
        }
        return out;
    }
};
""",
            trace=r"""
function run(n, k) {
  let b = 1 << (n - 1), q = k - 1; const T = 3 * b; A.step(`${3} · ${b} = ${T} strings of length ${n} exist. Counting from 0, look for number ${q}.`, A.vars({ strings: T, index: q })); if (q >= T) { A.step(`${q} is too large: the last one has number ${T - 1}.`, A.vars({ strings: T, index: q })); A.step('Every first letter has its block.', A.arr('block sizes', [b, b, b])); A.step(`After three blocks, ${T} strings are used up.`, A.vars({ missing: k - T })); A.step('No such string.', A.text('Result', '""', 'bad')); return; } let o = 'abc'[Math.floor(q / b)]; A.step(`Each first letter begins ${b} string${b > 1 ? 's' : ''}: ${q} / ${b} gives ${o}.`, A.arr('blocks', ['a', 'b', 'c'], { hl: { [Math.floor(q / b)]: 'ok' } }), A.chars('string', o)); while (o.length < n) { q %= b; b /= 2; const C = [...'abc'].filter(c => c !== o.at(-1)), i = q < b ? 0 : 1; const p = o.at(-1); o += C[i]; A.step(`After ${p}: ${C[0]} for the first ${b}, ${C[1]} for the next ${b}. Number ${q} gives ${C[i]}.`, A.arr('allowed', C, { hl: { [i]: 'ok' } }), A.chars('string', o, { hl: { [o.length - 1]: 'cur' } }), A.vars({ index: q, 'block size': b })); } A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Four letters', 'n = 4, k = 17', () => run(4, 17));
A.scenario('Too few strings', 'n = 2, k = 7', () => run(2, 7));
""",
        ),
    ],
)
