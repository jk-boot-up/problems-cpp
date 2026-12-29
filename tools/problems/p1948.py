"""1948. Delete Duplicate Folders in System"""

PROBLEM = dict(
    num=1948,
    slug='delete-duplicate-folders-in-system',
    title='Delete Duplicate Folders in System',
    diff='Hard',
    topic='Trie',
    spec=r"""
Each path is a list of folder names from the root. Two folders are identical if they contain the same non-empty set of identical subfolders (their own names do not matter). All identical folders are marked together with their subfolders and then deleted once. Return the remaining paths in any order.

**Example**
```
[[a],[c],[d],[a,b],[c,b],[d,a]] → [[d],[d,a]]
[[a,b],[c,d],[c],[a]]           → all four paths
```

**Constraints**
* up to `2 * 10^4` paths, each parent folder is also given
""",
    test=r"""
static std::set<std::vector<std::string>> kept(const std::vector<std::string>& paths) {
    std::vector<std::vector<std::string>> in;
    for (const std::string& p : paths) in.push_back(split(p, '/'));
    return asSet(DuplicateFolders().deleteDuplicateFolder(in));
}

TEST(examples) {
    expectEqual(std::set<std::vector<std::string>>{{"d"}, {"d", "a"}}, kept({"a", "c", "d", "a/b", "c/b", "d/a"}));
    expectEqual(std::set<std::vector<std::string>>{{"c"}, {"c", "b"}, {"a"}, {"a", "b"}},
                kept({"a", "c", "a/b", "c/b", "a/b/x", "a/b/x/y", "w", "w/y"}));
    expectEqual(4, std::ssize(kept({"a/b", "c/d", "c", "a"})));
}
""",
    versions=[
        dict(
            name='Write out whole subtrees',
            idea='The key of a folder is the complete text of everything inside.',
            approach=r"""
**Serialization.** The text of a folder contains the texts of all subfolders in parentheses. In a deep chain, each level repeats everything below, so the texts can become long.

* Time: **O(L²)** — for deep trees, every level copies the text below it.
* Space: **O(L²)** — all the texts.
""",
            code=r"""
class DuplicateFolders {
    struct Folder {
        std::map<std::string, Folder> children;
        std::string text;
    };

    MyHashMap<std::string, int> count;

public:
    std::vector<std::vector<std::string>> deleteDuplicateFolder(const std::vector<std::vector<std::string>>& paths) {
        Folder root;
        for (const std::vector<std::string>& path : paths) {
            Folder* folder = &root;
            for (const std::string& name : path) folder = &folder->children[name];
        }
        write(root);
        std::vector<std::vector<std::string>> kept;
        std::vector<std::string> path;
        collect(root, path, kept);
        return kept;
    }

private:
    /** Writes the content of the folder as text and counts how often each text occurs. */
    void write(Folder& folder) {
        if (folder.children.empty()) return;
        for (auto& [name, child] : folder.children) {
            write(child);
            folder.text += name + "(" + child.text + ")";
        }
        ++count[folder.text];
    }

    void collect(const Folder& folder, std::vector<std::string>& path, std::vector<std::vector<std::string>>& kept) {
        for (const auto& [name, child] : folder.children) {
            if (count.getOrDefault(child.text, 0) > 1) continue;
            path.push_back(name);
            kept.push_back(path);
            collect(child, path, kept);
            path.pop_back();
        }
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(P) {
  const all = [...P].sort(), S = {}, C = {}; const kids = p => all.filter(q => q.startsWith(p + '/') && !q.slice(p.length + 1).includes('/')), V = h => A.arr('folders', all, { noIdx: true, hl: h }); A.step('The folders with all subfolders.', V({})); const f = p => { const k = kids(p); k.forEach(f); S[p] = k.map(q => `${q.split('/').pop()}(${S[q]})`).join(''); if (S[p]) C[S[p]] = (C[S[p]] || 0) + 1; A.step(S[p] ? `${p} contains ${S[p]}.` : `${p} is empty.`, V({ [all.indexOf(p)]: C[S[p]] > 1 ? 'bad' : 'cur' }), A.map('count of texts', C, { hl: S[p] })); }; all.filter(p => !p.includes('/')).forEach(f); const D = all.filter(p => C[S[p]] > 1), R = all.filter(p => !D.some(d => p === d || p.startsWith(d + '/'))); A.step(D.length ? `Delete ${D.join(', ')} with everything inside.` : 'All texts are different.', V(Object.fromEntries(all.map((p, i) => [i, R.includes(p) ? 'ok' : 'bad'])))); A.step(`${R.length} folder${R.length === 1 ? '' : 's'} remain.`, A.arr('Result', R, { noIdx: true }));
}
A.scenario('Two equal folders', '6 folders', () => run(['a', 'c', 'd', 'a/b', 'c/b', 'd/a']));
""",
        ),
        dict(
            name='Number the shapes',
            idea='Equal subtrees get the same number, so folders are compared by a single integer.',
            approach=r"""
**Bottom up.** Build a tree of folders with sorted children. The shape of a folder is described by the names of its children together with their shape numbers. A map gives equal descriptions the same number. Empty folders have shape 0 and never count as duplicates. Afterwards, walk from the root and skip all folders whose shape occurs more than once.

* Time: **O(L log L)** — `L` is the total length of all paths; the children are kept sorted.
* Space: **O(L)** — tree and descriptions; numbers keep these short.
""",
            code=r"""
class DuplicateFolders {
    struct Folder {
        std::map<std::string, Folder> children;
        int shape = 0;
    };

    MyHashMap<std::string, int> shapes;
    MyHashMap<int, int> count;

public:
    std::vector<std::vector<std::string>> deleteDuplicateFolder(const std::vector<std::vector<std::string>>& paths) {
        Folder root;
        for (const std::vector<std::string>& path : paths) {
            Folder* folder = &root;
            for (const std::string& name : path) folder = &folder->children[name];
        }
        number(root);
        std::vector<std::vector<std::string>> kept;
        std::vector<std::string> path;
        collect(root, path, kept);
        return kept;
    }

private:
    /** Gives folders with equal content the same number and counts how often each number occurs. */
    void number(Folder& folder) {
        if (folder.children.empty()) return;
        std::string key;
        for (auto& [name, child] : folder.children) {
            number(child);
            key += name + std::to_string(child.shape) + "/";
        }
        shapes.putIfAbsent(key, static_cast<int>(shapes.size()) + 1);
        folder.shape = shapes.at(key);
        ++count[folder.shape];
    }

    void collect(const Folder& folder, std::vector<std::string>& path, std::vector<std::vector<std::string>>& kept) {
        for (const auto& [name, child] : folder.children) {
            if (count.getOrDefault(child.shape, 0) > 1) continue;
            path.push_back(name);
            kept.push_back(path);
            collect(child, path, kept);
            path.pop_back();
        }
    }
};
""",
            trace=r"""
function run(P) {
  const all = [...P].sort(), K = {}, N = {}, S = {}, C = {}; const kids = p => all.filter(q => q.startsWith(p + '/') && !q.slice(p.length + 1).includes('/')), V = h => [A.arr('folders', all, { noIdx: true, hl: h }), A.arr('shape', all.map(p => S[p] ?? ''), { noIdx: true, hl: h })]; A.step('The folders with all subfolders.', V({})); const f = p => { const k = kids(p); k.forEach(f); const i = all.indexOf(p); if (!k.length) { S[p] = 0; A.step(`${p} is empty: shape 0.`, V({ [i]: 'cur' }), A.map('shape numbers', K)); return; } const d = k.map(q => q.split('/').pop() + S[q]).join('/'), o = d in K; K[d] ??= Object.keys(K).length + 1; S[p] = K[d]; C[S[p]] = (C[S[p]] || 0) + 1; A.step(`${p} contains ${d.replaceAll('/', ', ')}: ${o ? 'known' : 'new'} shape ${S[p]}.`, V({ [i]: o ? 'bad' : 'cur' }), A.map('shape numbers', K, { hl: d })); }; all.filter(p => !p.includes('/')).forEach(f); const D = all.filter(p => C[S[p]] > 1), R = all.filter(p => !D.some(d => p === d || p.startsWith(d + '/'))); A.step(D.length ? `Shapes that occur more than once: ${D.join(', ')}. Delete them with everything inside.` : 'All shapes are different.', V(Object.fromEntries(all.map((p, i) => [i, R.includes(p) ? 'ok' : 'bad'])))); A.step(`${R.length} folder${R.length === 1 ? '' : 's'} remain.`, A.arr('Result', R, { noIdx: true }));
}
A.scenario('Two equal folders', '6 folders', () => run(['a', 'c', 'd', 'a/b', 'c/b', 'd/a']));
A.scenario('Equal folders at different depths', '8 folders', () => run(['a', 'c', 'a/b', 'c/b', 'a/b/x', 'a/b/x/y', 'w', 'w/y']));
""",
        ),
    ],
)
