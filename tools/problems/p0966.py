"""966. Vowel Spellchecker"""

PROBLEM = dict(
    num=966,
    slug='vowel-spellchecker',
    title='Vowel Spellchecker',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
For each query, return the first rule that applies: the exact word; the first word in the list that is equal apart from upper and lower case; the first word that is equal if, in addition, any vowel may be replaced by any other vowel; otherwise `""`.

**Example**
```
wordlist = ["KiTe","kite","hare","Hare"]
queries: "kite" → "kite", "Kite" → "KiTe", "HARE" → "hare", "Hear" → "", "keti" → "KiTe", "keet" → ""
```

**Constraints**
* up to `5000` words and queries of up to `7` letters
""",
    test=r"""
static VowelSpellchecker solution;

TEST(examples) {
    expectEqual({"kite", "KiTe", "KiTe", "Hare", "hare", "", "", "KiTe", "", "KiTe"},
                solution.spellchecker({"KiTe", "kite", "hare", "Hare"}, {"kite", "Kite", "KiTe", "Hare", "HARE", "Hear",
                                                                         "hear", "keti", "keet", "keto"}));
    expectEqual({"yellow"}, solution.spellchecker({"yellow"}, {"YellOw"}));
}
""",
    versions=[
        dict(
            name='Compare with every word',
            idea='Go through the word list for each query and rule.',
            approach=r"""
**Without tables.** Keep the first match under each rule while scanning; an exact match ends the search.

* Time: **O(w · q)** — every query with every word.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class VowelSpellchecker {
public:
    std::vector<std::string> spellchecker(const std::vector<std::string>& wordlist,
                                          const std::vector<std::string>& queries) {
        std::vector<std::string> out;
        for (const std::string& q : queries) {
            std::optional<std::string> exact, lower, masked;
            for (const std::string& w : wordlist) {
                if (w == q) exact = w;
                if (!lower && toLowerCase(w) == toLowerCase(q)) lower = w;
                if (!masked && similar(w, q)) masked = w;
            }
            out.push_back(exact ? *exact : lower ? *lower : masked.value_or(""));
        }
        return out;
    }

private:
    bool similar(const std::string& a, const std::string& b) {
        if (a.size() != b.size()) return false;
        for (int i = 0; i < std::ssize(a); ++i) {
            int x = std::tolower(a[i]), y = std::tolower(b[i]);
            if (x != y && (!isVowel(x) || !isVowel(y))) return false;
        }
        return true;
    }

    static bool isVowel(int c) { return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u'; }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(W, Q) {
  const m = w => w.toLowerCase().replace(/[aeiou]/g, '*'), o = []; A.step('Compare each query with the whole list.', A.arr('wordlist', W), A.arr('queries', Q)); Q.forEach((q, i) => { const a = W.indexOf(q), b = W.findIndex(w => w.toLowerCase() === q.toLowerCase()), c = W.findIndex(w => m(w) === m(q)), k = a >= 0 ? a : b >= 0 ? b : c; o.push(k < 0 ? '""' : W[k]); A.step(k < 0 ? `"${q}": no word is similar.` : `"${q}": "${W[k]}" is ${a >= 0 ? 'equal' : b >= 0 ? 'equal apart from the case' : 'equal apart from vowels'}.`, A.arr('wordlist', W, { hl: k < 0 ? Object.fromEntries(W.map((_, j) => [j, 'bad'])) : { [k]: 'ok' } }), A.arr('queries', Q, { hl: { [i]: 'cur' } }), A.arr('answers', o, { noIdx: true })); }); A.step('All queries are answered.', A.arr('Result', o, { noIdx: true }));
}
A.scenario('All three rules', '6 queries', () => run(['KiTe', 'kite', 'hare', 'Hare'], ['kite', 'Kite', 'HARE', 'Hear', 'keti', 'keet']));
""",
        ),
        dict(
            name='Three lookups',
            idea='Exact words, words in lower case, and words with masked vowels each get their own table.',
            approach=r"""
**Normal forms.** Two words match under a rule if their normal forms are equal: lower case for the second rule, and lower case with every vowel replaced by `*` for the third. Store the first word for each normal form with `putIfAbsent`.

* Time: **O(w + q)** — `w` words and `q` queries of constant length.
* Space: **O(w)** — one set and two maps.
""",
            code=r"""
class VowelSpellchecker {
public:
    std::vector<std::string> spellchecker(const std::vector<std::string>& wordlist,
                                          const std::vector<std::string>& queries) {
        MyHashSet<std::string> exact;
        MyHashMap<std::string, std::string> lower, masked;
        for (const std::string& w : wordlist) {
            exact.insert(w);
            lower.putIfAbsent(toLowerCase(w), w);
            masked.putIfAbsent(mask(w), w);
        }
        std::vector<std::string> out;
        for (const std::string& q : queries) {
            out.push_back(exact.contains(q) ? q : lower.getOrDefault(toLowerCase(q), masked.getOrDefault(mask(q), "")));
        }
        return out;
    }

private:
    /** Lower case, with every vowel replaced by a star. */
    std::string mask(const std::string& w) {
        std::string out = toLowerCase(w);
        for (char& c : out) {
            if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') c = '*';
        }
        return out;
    }
};
""",
            trace=r"""
function run(W, Q) {
  const L = {}, M = {}, m = w => w.toLowerCase().replace(/[aeiou]/g, '*'); W.forEach(w => { L[w.toLowerCase()] ??= w; M[m(w)] ??= w; }); A.step('Exact words.', A.hashTable('exact', new Set(W))); A.step('First word for each lower-case form.', A.map('lower case', L)); A.step('First word for each form with masked vowels.', A.map('masked vowels', M)); const o = []; for (const q of Q) { const a = W.includes(q), b = L[q.toLowerCase()], c = M[m(q)], r = a ? q : b ?? c ?? ''; o.push(r || '""'); A.step(a ? `"${q}" is an exact word.` : b ? `"${q}": lower case "${q.toLowerCase()}" gives "${b}".` : c ? `"${q}": masked "${m(q)}" gives "${c}".` : `"${q}": masked "${m(q)}" is unknown.`, a ? A.hashTable('exact', new Set(W), { hl: q }) : b ? A.map('lower case', L, { hl: q.toLowerCase() }) : A.map('masked vowels', M, { hl: m(q) }), A.arr('answers', o, { noIdx: true })); } A.step('All queries are answered.', A.arr('Result', o, { noIdx: true }));
}
A.scenario('All three rules', '6 queries', () => run(['KiTe', 'kite', 'hare', 'Hare'], ['kite', 'Kite', 'HARE', 'Hear', 'keti', 'keet']));
A.scenario('Several vowels', '3 queries', () => run(['Yellow', 'bark'], ['yolliw', 'BARK', 'burk']));
""",
        ),
    ],
)
