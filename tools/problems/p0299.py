"""299. Bulls and Cows"""

PROBLEM = dict(
    num=299,
    slug='bulls-and-cows',
    title='Bulls and Cows',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Given a `secret` and a `guess` of the same length (digits only), return the hint `"xAyB"`: `x` **bulls** (right digit, right position)
and `y` **cows** (digits in the guess that are in the secret but in the wrong position, each secret digit used at most once).

**Example**
```
secret = "1807", guess = "7810" → "1A3B"
secret = "1123", guess = "0111" → "1A1B"
```

**Constraints**
* `1 <= length <= 1000`
""",
    test=r"""
static BullsAndCows solution;

static void hints(const std::string& secret, const std::string& guess, const std::string& expected) {
    expectEqual(expected, solution.getHint(secret, guess));
}

TEST(hintsTable) {
    hints("1807", "7810", "1A3B");
    hints("1123", "0111", "1A1B");
    hints("1", "0", "0A0B");
    hints("1", "1", "1A0B");
    hints("1122", "2211", "0A4B");
    hints("1122", "1222", "3A0B");
}
""",
    versions=[
        dict(
            name='Bulls first, then cows',
            idea='Mark the bulls, then search a free partner for each other digit.',
            approach=r"""
**Two passes with marks.** A digit of the secret can be used once only. Bulls must be found first, so that no cow takes their partner.

* Time: **O(n²)** — a search per digit.
* Space: **O(n)** — the marks.
""",
            code=r"""
class BullsAndCows {
public:
    std::string getHint(const std::string& secret, const std::string& guess) {
        int n = std::ssize(secret), bulls = 0, cows = 0;
        std::vector<bool> used(n);
        for (int i = 0; i < n; ++i)
            if (secret[i] == guess[i]) {
                used[i] = true;
                ++bulls;
            }
        for (int i = 0; i < n; ++i) {
            if (secret[i] == guess[i]) continue;
            int j = 0;
            while (j < n && (used[j] || secret[j] != guess[i])) ++j;
            if (j == n) continue;
            used[j] = true;
            ++cows;
        }
        return std::to_string(bulls) + "A" + std::to_string(cows) + "B";
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, g) {
  const U = {}; let b = 0, c = 0; A.step('Search the bulls first.', A.chars('secret', s), A.chars('guess', g)); [...s].forEach((x, i) => { if (x === g[i]) { U[i] = 'ok'; b++; } }); A.step(`${b} bull${b === 1 ? '' : 's'}.`, A.chars('secret', s, { hl: U }), A.chars('guess', g, { hl: U })); const B = { ...U }; [...g].forEach((x, i) => { if (B[i]) return; const j = [...s].findIndex((y, k) => !U[k] && y === x); if (j >= 0) c++; A.step(j < 0 ? `${x}: no free partner.` : `${x}: a cow, its partner is at ${j}.`, A.chars('secret', s, { hl: { ...U, ...(j < 0 ? {} : { [j]: 'cur' }) } }), A.chars('guess', g, { hl: { ...B, [i]: j < 0 ? 'bad' : 'cur' } }), A.vars({ bulls: b, cows: c })); if (j >= 0) U[j] = 'sel'; }); A.step(`${b}A${c}B.`, A.text('Result', `${b}A${c}B`, 'ok'));
}
A.scenario('One bull, three cows', '1807 and 7810', () => run('1807', '7810'));
A.scenario('Repeated digits', '1123 and 0111', () => run('1123', '0111'));
""",
        ),
        dict(
            name='One pass with a signed tally',
            idea='Count exact matches; for the rest, a signed digit tally tells you when a digit has a partner on the other side.',
            approach=r"""
**Signed counts.** For each position that is not a bull, add 1 for the secret digit and subtract 1 for the guess digit. If the secret
digit's tally was negative, an earlier guess digit was waiting for it: a cow. If the guess digit's tally was positive, an earlier secret
digit was waiting: a cow.

* Time: **O(n)** — one pass.
* Space: **O(1)** — ten counters.
""",
            code=r"""
class BullsAndCows {
public:
    std::string getHint(const std::string& secret, const std::string& guess) {
        int bulls = 0, cows = 0;
        std::vector<int> tally(10);
        for (int i = 0; i < std::ssize(secret); ++i) {
            int s = secret[i] - '0', g = guess[i] - '0';
            if (s == g) {
                ++bulls;
                continue;
            }
            if (tally[s]++ < 0) ++cows;
            if (tally[g]-- > 0) ++cows;
        }
        return std::to_string(bulls) + "A" + std::to_string(cows) + "B";
    }
};
""",
            trace=r"""
function run(secret, guess) {
  const t = new Array(10).fill(0); let bulls = 0, cows = 0;
  A.step('Walk both strings together. Exact matches are bulls; other digits go into a signed tally (+ for secret, − for guess).', A.chars('secret', secret), A.chars('guess', guess));
  for (let i = 0; i < secret.length; i++) {
    const s = +secret[i], g = +guess[i];
    if (s === g) { bulls++; A.step(`Position ${i}: both ${s}. Bull.`, A.chars('secret', secret, { hl: { [i]: 'ok' } }), A.chars('guess', guess, { hl: { [i]: 'ok' } }), A.vars({ bulls, cows })); continue; }
    const notes = [];
    if (t[s]++ < 0) { cows++; notes.push(`a guess ${s} was waiting → cow`); }
    if (t[g]-- > 0) { cows++; notes.push(`a secret ${g} was waiting → cow`); }
    A.step(`Position ${i}: secret ${s}, guess ${g}. ${notes.length ? notes.join('; ') : 'No partner yet; remember both'}.`, A.chars('secret', secret, { hl: { [i]: 'cur' } }), A.chars('guess', guess, { hl: { [i]: 'cur' } }), A.arr('tally by digit', t), A.vars({ bulls, cows }));
  }
  A.step(`Hint: ${bulls}A${cows}B.`, A.text('Result', `${bulls}A${cows}B`, 'ok'));
}
A.scenario('Classic', '1807 vs 7810', () => run('1807', '7810'));
A.scenario('Repeated digits', '1123 vs 0111', () => run('1123', '0111'));
""",
        ),
    ],
)
