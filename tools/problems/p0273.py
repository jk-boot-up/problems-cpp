"""273. Integer to English Words"""

PROBLEM = dict(
    num=273,
    slug='integer-to-english-words',
    title='Integer to English Words',
    diff='Hard',
    topic='String',
    spec=r"""
Convert a non-negative integer to its English words representation.

**Example**
```
123        → "One Hundred Twenty Three"
12345      → "Twelve Thousand Three Hundred Forty Five"
1234567    → "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
```

**Constraints**
* `0 <= num <= 2^31 - 1`
""",
    test=r"""
static IntegerToEnglish solution;

static void words(int num, const std::string& expected) { expectEqual(expected, solution.numberToWords(num)); }

TEST(wordsTable) {
    words(0, "Zero");
    words(5, "Five");
    words(13, "Thirteen");
    words(20, "Twenty");
    words(100, "One Hundred");
    words(123, "One Hundred Twenty Three");
    words(12345, "Twelve Thousand Three Hundred Forty Five");
    words(1234567, "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven");
    words(1000000, "One Million");
    words(1000010, "One Million Ten");
    words(2147483647,
          "Two Billion One Hundred Forty Seven Million Four Hundred Eighty Three Thousand Six Hundred Forty Seven");
}
""",
    versions=[
        dict(
            name='Recursion by the largest unit',
            idea='Split at the largest unit that fits and call the method for both parts.',
            approach=r"""
**One rule for all sizes.** For a unit such as Million, Thousand or Hundred, the text is: words of the quotient, the unit, words of the remainder. Below 100, tens and small numbers come from two tables. Empty parts add nothing.

* Time: **O(1)** — at most ten digits.
* Space: **O(1)** — short texts and a small recursion depth.
""",
            code=r"""
class IntegerToEnglish {
    inline static const std::vector<std::string> SMALL = {
        "",    "One",    "Two",    "Three",    "Four",     "Five",    "Six",     "Seven",     "Eight",    "Nine",
        "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    inline static const std::vector<std::string> TENS = {"",      "",      "Twenty",  "Thirty", "Forty",
                                                         "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    inline static const std::vector<int> VALUES = {1'000'000'000, 1'000'000, 1000, 100};
    inline static const std::vector<std::string> UNITS = {"Billion", "Million", "Thousand", "Hundred"};

public:
    std::string numberToWords(int num) { return num == 0 ? "Zero" : words(num); }

private:
    std::string words(int num) {
        for (int i = 0; i < std::ssize(VALUES); ++i)
            if (num >= VALUES[i]) return trim(words(num / VALUES[i]) + " " + UNITS[i] + " " + words(num % VALUES[i]));
        if (num < 20) return SMALL[num];
        return trim(TENS[num / 10] + " " + SMALL[num % 10]);
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(n) {
  const S = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen'], T = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy', 'Eighty', 'Ninety'], U = [[1e9, 'Billion'], [1e6, 'Million'], [1000, 'Thousand'], [100, 'Hundred']], K = []; A.step(`Write ${n} in words.`, A.vars({ num: n })); const f = x => { const u = U.find(y => x >= y[0]); if (u) { const q = Math.floor(x / u[0]), r = x % u[0]; A.step(`${x} = ${q} ${u[1]}${r ? ` and ${r}` : ''}.`, A.stack('open calls', K.slice()), A.vars({ quotient: q, remainder: r })); K.push(`${x}: ${u[1]}`); const t = `${f(q)} ${u[1]} ${r ? f(r) : ''}`.trim(); K.pop(); A.step(`${x}: ${t}.`, A.stack('open calls', K.slice()), A.text('words', t, 'ok')); return t; } const t = x < 20 ? S[x] : `${T[Math.floor(x / 10)]} ${S[x % 10]}`.trim(); A.step(`${x} is in the tables: ${t}.`, A.stack('open calls', K.slice()), A.text('words', t)); return t; }; const r = f(n); A.step('Done.', A.text('Result', r, 'ok'));
}
A.scenario('Millions', '1234567', () => run(1234567));
A.scenario('Almost only zeros', '1000010', () => run(1000010));
""",
        ),
        dict(
            name='Three-digit groups',
            idea='Split into groups of three digits; each group is spelled the same way, followed by Billion, Million or Thousand.',
            approach=r"""
**Groups of three.** From the billions down, take each three-digit chunk. Spell a chunk as `"<d> Hundred"` (if any) plus either a word for
1–19 or a tens word and an optional unit word, then add the group's scale word. Skip empty chunks so `1000010` reads "One Million Ten".
`0` is the only input that says "Zero".

* Time: **O(1)** — at most four groups.
* Space: **O(1)** — the output is bounded.
""",
            code=r"""
class IntegerToEnglish {
    inline static const std::vector<std::string> BELOW_20 = {
        "",    "One",    "Two",    "Three",    "Four",     "Five",    "Six",     "Seven",     "Eight",    "Nine",
        "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    inline static const std::vector<std::string> TENS = {"",      "",      "Twenty",  "Thirty", "Forty",
                                                         "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    inline static const std::vector<std::string> SCALES = {"", "Thousand", "Million", "Billion"};
    inline static const std::vector<int> DIVISORS = {1, 1'000, 1'000'000, 1'000'000'000};

public:
    std::string numberToWords(int num) {
        if (num == 0) return "Zero";
        std::vector<std::string> words;
        for (int g = 3; g >= 0; --g) {
            int chunk = num / DIVISORS[g] % 1000;
            if (chunk == 0) continue;
            spell(chunk, words);
            if (g > 0) words.push_back(SCALES[g]);
        }
        return join(words, " ");
    }

private:
    void spell(int n, std::vector<std::string>& words) {
        if (n >= 100) {
            words.push_back(BELOW_20[n / 100]);
            words.push_back("Hundred");
            n %= 100;
        }
        if (n >= 20) {
            words.push_back(TENS[n / 10]);
            n %= 10;
        }
        if (n > 0) words.push_back(BELOW_20[n]);
    }
};
""",
            trace=r"""
const B20 = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen'];
const TENS = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy', 'Eighty', 'Ninety'], SC = ['', 'Thousand', 'Million', 'Billion'];
function spell(n) { const w = []; if (n >= 100) { w.push(B20[Math.floor(n / 100)], 'Hundred'); n %= 100; } if (n >= 20) { w.push(TENS[Math.floor(n / 10)]); n %= 10; } if (n) w.push(B20[n]); return w; }
function run(num) {
  const groups = []; for (let g = 3; g >= 0; g--) groups.push(Math.floor(num / 1000 ** g) % 1000);
  A.step(`Split ${num.toLocaleString('en-US')} into groups of three digits: billions, millions, thousands, ones.`, A.arr('groups', groups.map(String), { noIdx: true }));
  const words = [];
  groups.forEach((c, k) => {
    const g = 3 - k;
    if (!c) { A.step(`The ${SC[g] || 'ones'} group is 0: skip it.`, A.arr('groups', groups.map(String), { noIdx: true, hl: { [k]: 'dim' } })); return; }
    const w = spell(c); words.push(...w); if (g) words.push(SC[g]);
    A.step(`${c} → "${w.join(' ')}"${g ? ` + "${SC[g]}"` : ''}.`, A.arr('groups', groups.map(String), { noIdx: true, hl: { [k]: 'cur' } }), A.text('Words so far', words.join(' ')));
  });
  A.step('Join the words with spaces.', A.text('Result', words.join(' '), 'ok'));
}
A.scenario('Millions', '1234567', () => run(1234567));
A.scenario('Empty group', '1000010', () => run(1000010));
""",
        ),
    ],
)
