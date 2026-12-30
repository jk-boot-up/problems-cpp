"""1268. Search Suggestions System"""

PROBLEM = dict(
    num=1268,
    slug='search-suggestions-system',
    title='Search Suggestions System',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
As each character of `searchWord` is typed, suggest up to three products that start with the typed prefix, in lexicographic order.
Return the list of suggestions after each character.

**Example**
```
products = ["mobile","mouse","moneypot","monitor","mousepad"], searchWord = "mouse"
→ [["mobile","moneypot","monitor"],["mobile","moneypot","monitor"],["mouse","mousepad"],["mouse","mousepad"],["mouse","mousepad"]]
```

**Constraints**
* `1 <= products.length <= 1000`
""",
    test=r"""
static SearchSuggestions solution;

TEST(example) {
    std::vector<std::string> top = {"mobile", "moneypot", "monitor"};
    std::vector<std::string> mouse = {"mouse", "mousepad"};
    expectEqual({top, top, mouse, mouse, mouse},
                solution.suggestedProducts({"mobile", "mouse", "moneypot", "monitor", "mousepad"}, "mouse"));
}

TEST(noMatches) {
    expectEqual({{"havana"}, {"havana"}, {"havana"}, {"havana"}, {"havana"}, {"havana"}},
                solution.suggestedProducts({"havana"}, "havana"));
    expectEqual({{}, {}}, solution.suggestedProducts({"abc"}, "xy"));
}
""",
    versions=[
        dict(
            name='Test all products',
            idea='Sort once and scan the whole list for each prefix.',
            approach=r"""
**Linear search.** In the sorted list, the first three products with the prefix are the suggestions. For each typed letter, begin again from the front.

* Time: **O(n log n + L · n)** — sorting and one scan per letter; comparing texts costs their length in addition.
* Space: **O(n)** — a sorted copy.
""",
            code=r"""
class SearchSuggestions {
public:
    std::vector<std::vector<std::string>> suggestedProducts(std::vector<std::string> products,
                                                            const std::string& searchWord) {
        std::sort(products.begin(), products.end());
        std::vector<std::vector<std::string>> out;
        for (int length = 1; length <= std::ssize(searchWord); ++length) {
            std::string prefix = searchWord.substr(0, length);
            std::vector<std::string> found;
            for (const std::string& product : products) {
                if (found.size() == 3) break;
                if (product.starts_with(prefix)) found.push_back(product);
            }
            out.push_back(std::move(found));
        }
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(P, w) {
  P = P.slice().sort(); const O = {}; A.step('Sort the products.', A.arr('products', P)); for (let l = 1; l <= w.length; l++) { const p = w.slice(0, l), H = P.map((_, i) => i).filter(i => P[i].startsWith(p)), T = H.slice(0, 3); O[p] = T.map(i => P[i]).join(', ') || 'nothing'; A.step(`"${p}": ${H.length} product${H.length === 1 ? ' fits' : 's fit'}${H.length > 3 ? ', take the first three' : ''}.`, A.arr('products', P, { hl: Object.fromEntries(H.map((i, k) => [i, k < 3 ? 'ok' : 'sel'])) }), A.map('suggestions', O, { hl: p })); } A.step('The whole word is typed.', A.map('Result', O));
}
A.scenario('Word mouse', 'five products', () => run(['mobile', 'mouse', 'moneypot', 'monitor', 'mousepad'], 'mouse'));
A.scenario('No suggestion at the end', 'tax', () => run(['tap', 'tar', 'top', 'cap'], 'tax'));
""",
        ),
        dict(
            name='Sort + binary search per prefix',
            idea='Sort the products; for each typed prefix, binary-search where it would start and take up to three matches from there.',
            approach=r"""
**Lower bound.** Sort products. Products sharing a prefix are contiguous, so binary-search the first product `>= prefix` and take up to three
that start with the prefix.

* Time: **O(n log n + L·(log n + 3))** — sorting plus a search per prefix (string comparisons cost O(L)).
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class SearchSuggestions {
public:
    std::vector<std::vector<std::string>> suggestedProducts(const std::vector<std::string>& products,
                                                            const std::string& searchWord) {
        std::vector<std::string> sorted = products;
        std::sort(sorted.begin(), sorted.end());
        std::vector<std::vector<std::string>> out;
        for (int len = 1; len <= std::ssize(searchWord); ++len) {
            std::string prefix = searchWord.substr(0, len);
            int lo = 0, hi = std::ssize(sorted);
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (sorted[mid].compare(prefix) < 0) lo = mid + 1;
                else hi = mid;
            }
            std::vector<std::string> picks;
            for (int i = lo; i < std::ssize(sorted) && std::ssize(picks) < 3 && sorted[i].starts_with(prefix); ++i)
                picks.push_back(sorted[i]);
            out.push_back(std::move(picks));
        }
        return out;
    }
};
""",
            trace=r"""
function run(products, word) {
  const s = products.slice().sort();
  A.step('Sort the products. Products sharing a prefix sit next to each other.', A.arr('sorted products', s));
  for (let len = 1; len <= word.length; len++) {
    const pre = word.slice(0, len); let lo = 0; while (lo < s.length && s[lo] < pre) lo++;
    const picks = []; for (let i = lo; i < s.length && picks.length < 3 && s[i].startsWith(pre); i++) picks.push(i);
    A.step(`Typed "${pre}": binary search lands at index ${lo}; take up to three products starting with "${pre}".`, A.arr('sorted products', s, { hl: Object.fromEntries(s.map((p, i) => [i, picks.includes(i) ? 'ok' : p.startsWith(pre) ? 'sel' : 'dim'])) }), A.arr('suggestions', picks.map(i => s[i])));
  }
}
A.scenario('mouse', 'searchWord = "mouse"', () => run(['mobile', 'mouse', 'moneypot', 'monitor', 'mousepad'], 'mouse'));
""",
        ),
    ],
)
