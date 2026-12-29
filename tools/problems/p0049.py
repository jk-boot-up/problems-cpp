"""49. Group Anagrams"""

PROBLEM = dict(
    num=49,
    slug='group-anagrams',
    title='Group Anagrams',
    diff='Medium',
    topic='Hashmap',
    spec=r"""
Group the strings in `strs` so that anagrams are together. Return the groups in any order.

**Example 1**
```
Input:  strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
```

**Example 2**
```
Input:  strs = [""]
Output: [[""]]
```

**Constraints**
* `1 <= strs.length <= 10^4`, `0 <= strs[i].length <= 100`; lowercase letters.
""",
    test=r"""
static GroupAnagrams solution;

static std::set<std::set<std::string>> normalize(const std::vector<std::vector<std::string>>& groups) {
    std::set<std::set<std::string>> out;
    for (const std::vector<std::string>& g : groups) out.insert(asSet(g));
    return out;
}

TEST(example1) {
    expectEqual(std::set<std::set<std::string>>{std::set<std::string>{"bat"}, std::set<std::string>{"nat", "tan"},
                                                std::set<std::string>{"ate", "eat", "tea"}},
                normalize(solution.groupAnagrams({"eat", "tea", "tan", "ate", "nat", "bat"})));
}

TEST(emptyString) { expectEqual({{""}}, solution.groupAnagrams({""})); }

TEST(single) { expectEqual({{"a"}}, solution.groupAnagrams({"a"})); }
""",
    versions=[
        dict(
            name='Sorted-word key',
            idea="Sorting a word's letters gives the same key for all of its anagrams.",
            approach=r"""
**Sort each word.** The key is the word with its letters sorted, e.g. `"eat" → "aet"`.

* Time: **O(n·k log k)** — sorting each of n words of length k.
* Space: **O(n·k)** — the map stores every word.
""",
            code=r"""
class GroupAnagrams {
public:
    std::vector<std::vector<std::string>> groupAnagrams(const std::vector<std::string>& strs) {
        MyHashMap<std::string, std::vector<std::string>> groups;
        for (const std::string& s : strs) {
            std::string key = s;
            std::sort(key.begin(), key.end());
            groups[key].push_back(s);
        }
        return groups.values();
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(strs) {
  const g = new Map();
  strs.forEach((s, i) => {
    const key = [...s].sort().join('');
    if (!g.has(key)) g.set(key, []);
    g.get(key).push(s);
    A.step(`Sort "${s}" to get the key "${key}".`, A.arr('strs', strs, { hl: { [i]: 'cur' } }), A.hashTable('groups', g));
  });
  A.step(`${g.size} groups.`, A.arr('result', [...g.values()].map(x => `[${x.join(',')}]`)));
}
A.scenario('Classic', 'strs = ["eat","tea","tan","ate","nat","bat"]', () => run(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']));
""",
        ),
        dict(
            name='Letter-count key',
            idea='Give every word a key that is identical for all its anagrams, and group words by key.',
            approach=r"""
**Count signature.** The 26 letter counts themselves are the key. Anagrams share the same counts, so they share a key.
Collect words in a `MyHashMap` from the counts to the list of words.

* Time: **O(n·k)** — n words of length up to k; each key takes O(k + 26).
* Space: **O(n·k)** — the map stores every word.
""",
            code=r"""
class GroupAnagrams {
public:
    std::vector<std::vector<std::string>> groupAnagrams(const std::vector<std::string>& strs) {
        MyHashMap<std::vector<int>, std::vector<std::string>> groups;  // letter counts -> words
        for (const std::string& s : strs) {
            std::vector<int> count(26);
            for (char c : s) ++count[c - 'a'];
            groups[count].push_back(s);
        }
        return groups.values();
    }
};
""",
            trace=r"""
function run(strs) {
  const g = new Map();
  A.step('Give every word a key made from its letter counts. Anagrams share the same key.', A.arr('strs', strs), A.hashTable('groups', g));
  strs.forEach((s, i) => {
    const cnt = {}; for (const c of s) cnt[c] = (cnt[c] || 0) + 1;
    const key = Object.keys(cnt).sort().map(c => c + cnt[c]).join('') || '∅';
    const isNew = !g.has(key);
    if (isNew) g.set(key, []);
    g.get(key).push(s);
    A.step(`"${s}" has counts ${key}. ${isNew ? 'That is a new group.' : `It joins [${g.get(key).slice(0, -1).join(', ')}].`}`, A.arr('strs', strs, { hl: { [i]: 'cur' } }), A.hashTable('groups', g));
  });
  A.step(`${g.size} groups.`, A.arr('result', [...g.values()].map(x => `[${x.join(',')}]`), { hl: [...g.keys()].map((_, i) => [i, 'ok']) }));
}
A.scenario('Classic', 'strs = ["eat","tea","tan","ate","nat","bat"]', () => run(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']));
""",
        ),
    ],
)
