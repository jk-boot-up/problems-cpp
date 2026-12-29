"""843. Guess the Word"""

PROBLEM = dict(
    num=843,
    slug='guess-the-word',
    title='Guess the Word',
    diff='Hard',
    topic='Strings',
    spec=r"""
`words` holds unique six-letter words, one of them secret. `Master.guess(word)` returns the number of positions that match the secret, or -1 if the word is not in the list. Find the secret with at most `allowedGuesses` (10 to 30) calls.

**Example**
```
secret "acckzz", words ["acckzz","ccbazz","eiowzz","abcczz"] → found
secret "hamada", words ["hamada","khaled"]                    → found
```

**Constraints**
* `1 <= words.length <= 100`
""",
    test=r"""
static GuessTheWord solution;

static void check(const std::string& secret, const std::vector<std::string>& words) {
    bool found = false;
    int calls = 0;
    solution.findSecretWord(words, [&](const std::string& word) {
        ++calls;
        int matches = 0;
        for (int i = 0; i < 6; ++i) {
            if (word[i] == secret[i]) ++matches;
        }
        if (matches == 6) found = true;
        return matches;
    });
    expectTrue(found);
    expectTrue(calls <= 10);
}

TEST(examples) {
    check("acckzz", {"acckzz", "ccbazz", "eiowzz", "abcczz"});
    check("hamada", {"hamada", "khaled"});
    check("eiowzz", {"acckzz", "ccbazz", "eiowzz", "abcczz"});
    check("zzzzzz", {"zzzzzz"});
}
""",
    versions=[
        dict(
            name='Guess the first candidate',
            idea='Take any remaining word and filter by the answer.',
            approach=r"""
**Filter only.** Every guess still removes all words that contradict the answer, but the guess is not chosen carefully, so an unlucky list can need more calls.

* Time: **O(g · n)** — one filter per guess.
* Space: **O(n)** — the candidates.
""",
            code=r"""
class GuessTheWord {
public:
    /** Given by LeetCode: how many letters of the word are in the right place. */
    using Master = std::function<int(const std::string&)>;

    void findSecretWord(const std::vector<std::string>& words, const Master& guess) {
        std::vector<std::string> left = words;
        while (!left.empty()) {
            const std::string word = left.front();
            int answer = guess(word);
            if (answer == 6) return;
            std::erase_if(left, [&](const std::string& w) { return matches(w, word) != answer; });
        }
    }

private:
    static int matches(const std::string& a, const std::string& b) {
        int m = 0;
        for (int i = 0; i < 6; ++i) {
            if (a[i] == b[i]) ++m;
        }
        return m;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(W, secret) {
  const M = (a, b) => [...a].filter((c, i) => c === b[i]).length; let L = W.slice(), n = 0; A.step('Guess the first word that is still possible.', A.arr('candidates', L, { noIdx: true }));
  while (L.length) { const g = L[0], a = M(g, secret); n++; if (a === 6) { A.step(`"${g}" has 6 matches: found.`, A.arr('candidates', L, { noIdx: true, hl: { 0: 'ok' } })); break; } const k = L.filter(w => M(w, g) === a && w !== g); A.step(`"${g}" has ${a} match${a === 1 ? '' : 'es'}: ${k.length} word${k.length === 1 ? '' : 's'} fit${k.length === 1 ? 's' : ''} this answer.`, A.arr('candidates', L, { noIdx: true, hl: { ...Object.fromEntries(L.map((w, i) => [i, k.includes(w) ? 'ok' : 'bad'])), 0: 'cur' } })); L = k; }
  A.step(`Found with ${n} guesses.`, A.text('Result', secret, 'ok'));
}
A.scenario('Six words', 'secret "cobalt"', () => run(['planet', 'basalt', 'cabins', 'planer', 'comets', 'cobalt'], 'cobalt'));
""",
        ),
        dict(
            name='Minimax guess',
            idea='Guess the word whose worst answer leaves the fewest candidates, then keep only the words that fit the answer.',
            approach=r"""
**Use every answer.** After a guess with answer `m`, the secret matches the guess in exactly `m` positions, so drop all other words. To shrink the list quickly, pick the guess whose largest group of words with the same answer is as small as possible.

* Time: **O(g · n²)** — comparing all pairs for each of the `g` guesses.
* Space: **O(n)** — the candidates.
""",
            code=r"""
class GuessTheWord {
public:
    /** Given by LeetCode: how many letters of the word are in the right place. */
    using Master = std::function<int(const std::string&)>;

    void findSecretWord(const std::vector<std::string>& words, const Master& guess) {
        std::vector<std::string> left = words;
        while (!left.empty()) {
            const std::string word = best(left);
            int answer = guess(word);
            if (answer == 6) return;
            std::erase_if(left, [&](const std::string& w) { return matches(w, word) != answer; });
        }
    }

private:
    static std::string best(const std::vector<std::string>& left) {
        std::string best;
        int smallest = INT_MAX;
        for (const std::string& g : left) {
            std::vector<int> group(7);
            int worst = 0;
            for (const std::string& w : left) worst = std::max(worst, ++group[matches(g, w)]);
            if (worst < smallest) {
                smallest = worst;
                best = g;
            }
        }
        return best;
    }

    static int matches(const std::string& a, const std::string& b) {
        int m = 0;
        for (int i = 0; i < 6; ++i) {
            if (a[i] == b[i]) ++m;
        }
        return m;
    }
};
""",
            trace=r"""
function run(W, secret) {
  const M = (a, b) => [...a].filter((c, i) => c === b[i]).length; let L = W.slice(), n = 0; A.step('Any of these words can be the secret.', A.arr('candidates', L, { noIdx: true }));
  while (L.length) { const worst = L.map(g => { const c = {}; L.forEach(w => { const m = M(g, w); c[m] = (c[m] || 0) + 1; }); return Math.max(...Object.values(c)); }), k = worst.indexOf(Math.min(...worst)), g = L[k]; A.step(`Worst case left over for each guess. "${g}" is safest with ${worst[k]}.`, A.arr('candidates', L, { noIdx: true, hl: { [k]: 'cur' } }), A.arr('worst group', worst, { noIdx: true })); const a = M(g, secret); n++; if (a === 6) { A.step(`Guess ${g}: 6 matches. Found with ${n} guess${n > 1 ? 'es' : ''}.`, A.text('Result', g, 'ok')); return; } const keep = L.filter(w => M(w, g) === a && w !== g); A.step(`Guess ${g}: ${a} match${a === 1 ? '' : 'es'}. Keep the words that also share ${a} with it: ${keep.length}.`, A.arr('candidates', L, { noIdx: true, hl: Object.fromEntries(L.map((w, i) => [i, keep.includes(w) ? 'ok' : 'bad'])) })); L = keep; }
}
A.scenario('Six words', 'secret "cobalt"', () => run(['planet', 'cobalt', 'basalt', 'planer', 'comets', 'cabins'], 'cobalt'));
A.scenario('Four words', 'secret "abcczz"', () => run(['acckzz', 'ccbazz', 'eiowzz', 'abcczz'], 'abcczz'));
""",
        ),
    ],
)
