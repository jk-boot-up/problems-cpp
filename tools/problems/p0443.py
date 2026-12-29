"""443. String Compression"""

PROBLEM = dict(
    num=443,
    slug='string-compression',
    title='String Compression',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Compress `chars` in place: each run of a repeated character becomes the character followed by the run length (if the length is more than
1, written digit by digit). Return the new length.

**Example**
```
["a","a","b","b","c","c","c"] → 6, chars = ["a","2","b","2","c","3"]
["a"]                          → 1
["a","b","b","b","b","b","b","b","b","b","b","b","b"] → 4 ("a","b","1","2")
```

**Constraints**
* `1 <= chars.length <= 2000`
""",
    test=r"""
static StringCompression solution;

static std::string run(const std::string& s) {
    std::string c = s;
    return c.substr(0, solution.compress(c));
}

TEST(examples) {
    expectEqual("a2b2c3", run("aabbccc"));
    expectEqual("a", run("a"));
    expectEqual("ab12", run("abbbbbbbbbbbb"));
}
""",
    versions=[
        dict(
            name='Build a second string',
            idea='Write letters and counts to a second string, then copy it back.',
            approach=r"""
**Separate output.** With a separate buffer, nothing unread can be overwritten. The compressed text is never longer than the input, so it always fits.

* Time: **O(n)** — one pass and the copy.
* Space: **O(n)** — the buffer.
""",
            code=r"""
class StringCompression {
public:
    int compress(std::string& chars) {
        std::string out;
        int run = 0;
        for (int i = 0; i < std::ssize(chars); ++i) {
            ++run;
            if (i + 1 < std::ssize(chars) && chars[i + 1] == chars[i]) continue;
            out += chars[i];
            if (run > 1) out += std::to_string(run);
            run = 0;
        }
        for (int i = 0; i < std::ssize(out); ++i) chars[i] = out[i];
        return std::ssize(out);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  let o = '', r = 0; A.step('Count equal neighbours.', A.chars('chars', s)); [...s].forEach((c, i) => { r++; if (s[i + 1] === c) { A.step(`${c}: the run goes on.`, A.chars('chars', s, { range: [i - r + 1, i], hl: { [i]: 'cur' } }), A.chars('out', o || ' '), A.vars({ run: r })); return; } o += c + (r > 1 ? r : ''); A.step(`The run of ${c} ends with length ${r}: write ${c}${r > 1 ? r : ''}.`, A.chars('chars', s, { range: [i - r + 1, i], hl: { [i]: 'ok' } }), A.chars('out', o), A.vars({ run: r })); r = 0; }); A.step(`Copy back. The new length is ${o.length}.`, A.chars('Result', o));
}
A.scenario('Three runs', 'aabbccc', () => run('aabbccc'));
A.scenario('Single letters', 'abcc', () => run('abcc'));
""",
        ),
        dict(
            name='Read/write pointers',
            idea='Read each run of equal characters and write the character plus its count (if > 1) back into the same array.',
            approach=r"""
**Two pointers.** `read` finds the end of each run; `write` writes the character and, if the run is longer than 1, its digits. Writing
never overtakes reading, because a run's encoding is never longer than the run.

* Time: **O(n)** — each character is read once.
* Space: **O(1)** — in place.
""",
            code=r"""
class StringCompression {
public:
    int compress(std::string& chars) {
        int write = 0;
        for (int read = 0; read < std::ssize(chars);) {
            char c = chars[read];
            int start = read;
            while (read < std::ssize(chars) && chars[read] == c) ++read;
            chars[write++] = c;
            if (read - start > 1) {
                for (char d : std::to_string(read - start)) chars[write++] = d;
            }
        }
        return write;
    }
};
""",
            trace=r"""
function run(s) {
  const a = [...s]; let w = 0;
  for (let r = 0; r < a.length;) {
    const c = a[r], st = r; while (r < a.length && a[r] === c) r++;
    a[w++] = c; if (r - st > 1) for (const d of String(r - st)) a[w++] = d;
    A.step(`A run of ${r - st} '${c}': write "${c}${r - st > 1 ? r - st : ''}".`, A.arr('chars', a, { ptr: [[Math.min(w, a.length - 1), 'write'], [Math.min(r, a.length - 1), 'read']], hl: Object.fromEntries([...Array(w)].map((_, t) => [t, 'ok'])) }));
  }
  A.step(`New length: ${w} ("${a.slice(0, w).join('')}").`, A.text('Result', w, 'ok'));
}
A.scenario('Three runs', 'chars = aabbccc', () => run('aabbccc'));
""",
        ),
    ],
)
