"""692. Top K Frequent Words"""

PROBLEM = dict(
    num=692,
    slug='top-k-frequent-words',
    title='Top K Frequent Words',
    diff='Medium',
    topic='Heap',
    spec=r"""
Return the `k` most frequent words, sorted by frequency (highest first); equal frequencies are sorted alphabetically.

**Example**
```
["i","love","leetcode","i","love","coding"], k = 2 → ["i","love"]
["the","day","is","sunny","the","the","the","sunny","is","is"], k = 4 → ["the","is","sunny","day"]
```

**Constraints**
* `1 <= words.length <= 500`; `k` is valid.
""",
    test=r"""
static TopKFrequentWords solution;

TEST(examples) {
    expectEqual({"i", "love"}, solution.topKFrequent({"i", "love", "leetcode", "i", "love", "coding"}, 2));
    expectEqual({"the", "is", "sunny", "day"},
                solution.topKFrequent({"the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"}, 4));
}
""",
    versions=[
        dict(
            name='Sort all words',
            idea='Count, then sort the different words by frequency and name.',
            approach=r"""
**Complete sorting.** The comparator puts higher counts first and orders equal counts alphabetically. This sorts all words, although only `k` are needed.

* Time: **O(n log n)** — all words may be different.
* Space: **O(n)** — counts and the list.
""",
            code=r"""
class TopKFrequentWords {
public:
    std::vector<std::string> topKFrequent(const std::vector<std::string>& words, int k) {
        MyHashMap<std::string, int> count;
        for (const std::string& word : words) ++count[word];
        std::vector<std::string> unique = count.keys();
        std::sort(unique.begin(), unique.end(), [&](const std::string& a, const std::string& b) {
            int ca = count.at(a), cb = count.at(b);
            return ca != cb ? ca > cb : a < b;
        });
        unique.resize(k);
        return unique;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(W, k) {
  const C = new Map(); A.step('Count each word.', A.arr('words', W)); W.forEach((w, i) => { C.set(w, (C.get(w) || 0) + 1); A.step(`${w}: ${C.get(w)}.`, A.arr('words', W, { hl: { [i]: 'cur' } }), A.map('count', Object.fromEntries(C), { hl: w })); }); const U = [...C.keys()].sort((a, b) => C.get(b) - C.get(a) || (a < b ? -1 : 1)); A.step('Sort by count, equal counts by name.', A.arr('sorted', U.map(w => `${w}: ${C.get(w)}`))); A.step(`Take the first ${k}.`, A.arr('Result', U.slice(0, k)));
}
A.scenario('Equal counts', 'k = 2', () => run(['i', 'love', 'code', 'i', 'love', 'java'], 2));
A.scenario('Four words', 'k = 4', () => run(['the', 'day', 'is', 'sunny', 'the', 'the', 'the', 'sunny', 'is', 'is'], 4));
""",
        ),
        dict(
            name='Counting + bounded heap',
            idea="Count words, then keep a size-k heap ordered so the 'worst' word (lowest count, then largest alphabetically) is on top.",
            approach=r"""
**Bounded heap.** Count with `MyHashMap`. Push each word into a heap whose top is the least desirable word (lower count first, then
alphabetically later); pop when the size exceeds `k`. Pop all and reverse.

* Time: **O(n log k)** — heap operations of size k.
* Space: **O(n)** — the counts.
""",
            code=r"""
class TopKFrequentWords {
public:
    std::vector<std::string> topKFrequent(const std::vector<std::string>& words, int k) {
        MyHashMap<std::string, int> count;
        for (const std::string& w : words) ++count[w];
        // the worst word is on top: lowest count, and last in the alphabet among equals
        auto better = [&](const std::string& a, const std::string& b) {
            int ca = count.at(a), cb = count.at(b);
            return ca != cb ? ca > cb : a < b;
        };
        std::priority_queue<std::string, std::vector<std::string>, decltype(better)> heap(better);
        for (const std::string& w : count.keys()) {
            heap.push(w);
            if (std::ssize(heap) > k) heap.pop();
        }
        std::vector<std::string> out;
        for (; !heap.empty(); heap.pop()) out.push_back(heap.top());
        std::reverse(out.begin(), out.end());
        return out;
    }
};
""",
            trace=r"""
function run(words, k) {
  const cnt = new Map(); words.forEach(w => cnt.set(w, (cnt.get(w) || 0) + 1));
  A.step('Count every word.', A.hashTable('counts', cnt));
  const sorted = [...cnt.keys()].sort((a, b) => cnt.get(b) - cnt.get(a) || (a < b ? -1 : 1));
  A.step(`Order by count (highest first), ties alphabetically. A heap of size ${k} keeps only the best ${k} while scanning.`, A.arr('ranked', sorted.map(w => `${w}:${cnt.get(w)}`), { hl: Object.fromEntries(sorted.map((_, i) => [i, i < k ? 'ok' : 'dim'])) }));
  A.step(`Top ${k}: [${sorted.slice(0, k)}].`, A.text('Result', JSON.stringify(sorted.slice(0, k)), 'ok'));
}
A.scenario('k = 4', 'the, day, is, sunny …', () => run(['the', 'day', 'is', 'sunny', 'the', 'the', 'the', 'sunny', 'is', 'is'], 4));
""",
        ),
    ],
)
