"""535. Encode and Decode TinyURL"""

PROBLEM = dict(
    num=535,
    slug='encode-and-decode-tinyurl',
    title='Encode and Decode TinyURL',
    diff='Medium',
    topic='Design',
    spec=r"""
Design `encode(longUrl)`, which returns a short URL, and `decode(shortUrl)`, which returns the original one. How the short code is made is up to you.

**Example**
```
encode("https://leetcode.com/problems/design-tinyurl") → "http://tinyurl.com/…"
decode(that)                                          → the original URL
```

**Constraints**
* `1 <= url.length <= 10^4`
""",
    test=r"""
static TinyUrlCodec solution;

TEST(examples) {
    const std::string url = "https://leetcode.com/problems/design-tinyurl";
    expectEqual(url, solution.decode(solution.encode(url)));
    std::vector<std::string> codes;
    for (int i = 0; i < 200; ++i) codes.push_back(solution.encode(url + "/" + std::to_string(i)));
    for (int i = 0; i < 200; ++i) expectEqual(url + "/" + std::to_string(i), solution.decode(codes[i]));
    expectEqual(200, std::ssize(asSet(codes)));
}
""",
    versions=[
        dict(
            name='Random codes',
            idea='Draw six random symbols and store them in a map; draw again if the code is taken.',
            approach=r"""
**Codes that cannot be guessed.** With a counter, neighbouring codes are easy to guess. Random codes avoid that. A map from code to link decodes; repeated codes are extremely rare and simply drawn again.

* Time: **O(L)** — expected, per call.
* Space: **O(n · L)** — the map.
""",
            code=r"""
class TinyUrlCodec {
    inline static const std::string SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
    inline static const std::string BASE = "http://tinyurl.com/";
    MyHashMap<std::string, std::string> byCode;
    std::mt19937 random{std::random_device{}()};

public:
    std::string encode(const std::string& longUrl) {
        std::string code;
        do {
            std::string b;
            for (int i = 0; i < 6; ++i) b += SYMBOLS[std::uniform_int_distribution<int>(0, 61)(random)];
            code = b;
        } while (byCode.contains(code));
        byCode[code] = longUrl;
        return BASE + code;
    }

    std::string decode(const std::string& shortUrl) { return byCode.at(shortUrl.substr(std::ssize(BASE))); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(list) {
  const M = {}; A.step('Every link gets six random symbols.', A.map('code → link', M)); list.forEach(([u, tries]) => tries.forEach(c => { if (M[c]) A.step(`"${c}" is taken already: draw again.`, A.map('code → link', M, { hl: c })); else { M[c] = u; A.step(`Draw "${c}" for "${u}".`, A.map('code → link', M, { hl: c }), A.text('short URL', `tinyurl.com/${c}`, 'ok')); } })); const c = Object.keys(M)[0]; A.step(`decode "${c}": look it up.`, A.map('code → link', M, { hl: c }), A.text('Result', M[c], 'ok'));
}
A.scenario('One repeated draw', 'three links', () => run([['leetcode.com/problems', ['4e9iAk']], ['example.org/news', ['Zk02pq']], ['example.org/help', ['4e9iAk', 'mT7xQ1']]]));
""",
        ),
        dict(
            name='Counter in base 62',
            idea='Number the links and write the number with 62 symbols; the number leads straight back to the link.',
            approach=r"""
**Numbers as names.** Store each new link in a list; its index is unique. Writing the index in base 62 (digits, lower and upper case letters) keeps it short: six symbols are enough for 56 billion links. Decoding turns the symbols back into the index.

* Time: **O(L)** — reading or writing a URL of length `L`; the code itself has O(log n) symbols.
* Space: **O(n · L)** — the stored links.
""",
            code=r"""
class TinyUrlCodec {
    inline static const std::string SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
    inline static const std::string BASE = "http://tinyurl.com/";
    std::vector<std::string> urls;

public:
    std::string encode(const std::string& longUrl) {
        int id = std::ssize(urls);
        urls.push_back(longUrl);
        std::string code;
        do {
            code += SYMBOLS[id % 62];
            id /= 62;
        } while (id > 0);
        std::reverse(code.begin(), code.end());
        return BASE + code;
    }

    std::string decode(const std::string& shortUrl) {
        int id = 0;
        for (int i = std::ssize(BASE); i < std::ssize(shortUrl); ++i) {
            id = id * 62 + static_cast<int>(SYMBOLS.find(shortUrl[i]));
        }
        return urls[id];
    }
};
""",
            trace=r"""
function run(start, urls) {
  const Y = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', L = {}; let id = start, c = ''; A.step(`${start} links are stored already.`, A.vars({ 'next number': id })); urls.forEach(u => { let x = id; const d = []; do { d.unshift(x % 62); x = Math.floor(x / 62); } while (x); c = d.map(k => Y[k]).join(''); L[id] = u; A.step(`encode: "${u}" gets number ${id}.`, A.map('number → link', L)); A.step(`${id} in base 62 has the digits ${d.join(', ')}, written as "${c}".`, A.text('short URL', `tinyurl.com/${c}`, 'ok')); id++; }); let v = 0; [...c].forEach(ch => { const o = v; v = v * 62 + Y.indexOf(ch); A.step(`decode: '${ch}' is digit ${Y.indexOf(ch)}: ${o} × 62 + ${Y.indexOf(ch)} = ${v}.`, A.vars({ number: v })); }); A.step(`Number ${v} leads to "${L[v]}".`, A.map('number → link', L, { hl: v }), A.text('Result', L[v], 'ok'));
}
A.scenario('Two links', 'after 124 stored links', () => run(124, ['leetcode.com/problems', 'example.org/news']));
""",
        ),
    ],
)
