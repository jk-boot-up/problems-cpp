"""652. Find Duplicate Subtrees"""

PROBLEM = dict(
    num=652,
    slug='find-duplicate-subtrees',
    title='Find Duplicate Subtrees',
    diff='Medium',
    topic='Tree',
    spec=r"""
Return one root for each kind of subtree that occurs at least twice (same structure and values).

**Example**
```
[1,2,3,4,null,2,4,null,null,4] → [[2,4],[4]]
[2,1,1]                        → [[1]]
[2,2,2,3,null,3,null]          → [[2,3],[3]]
```

**Constraints**
* up to `5000` nodes, `-200 <= val <= 200`
""",
    test=r"""
static DuplicateSubtrees solution;

/** The duplicate subtrees in level-order notation, in a fixed order. */
static std::vector<std::vector<std::optional<int>>> solve(const std::vector<std::optional<int>>& tree) {
    std::vector<std::vector<std::optional<int>>> out;
    for (TreeNode* n : solution.findDuplicateSubtrees(TreeNode::of(tree))) out.push_back(TreeNode::toList(n));
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({{2, 4}, {4}}, solve({1, 2, 3, 4, null, 2, 4, null, null, 4}));
    expectEqual({{1}}, solve({2, 1, 1}));
    expectEqual({{2, 3}, {3}}, solve({2, 2, 2, 3, null, 3, null}));
    expectEqual({}, solve({1, 2, 3}));
}
""",
    versions=[
        dict(
            name='Serialize every subtree',
            idea='Write each subtree as text and count equal texts.',
            approach=r"""
**Full text as key.** The text contains the whole subtree, including marks for missing children. In a chain, the texts together grow quadratically.

* Time: **O(n²)** — building and hashing long texts.
* Space: **O(n²)** — all texts.
""",
            code=r"""
class DuplicateSubtrees {
public:
    std::vector<TreeNode*> findDuplicateSubtrees(TreeNode* root) {
        std::vector<TreeNode*> out;
        MyHashMap<std::string, int> count;
        text(root, count, out);
        return out;
    }

private:
    std::string text(TreeNode* node, MyHashMap<std::string, int>& count, std::vector<TreeNode*>& out) {
        if (node == nullptr) return "#";
        std::string s =
            std::to_string(node->val) + "(" + text(node->left, count, out) + "," + text(node->right, count, out) + ")";
        if ((++count[s]) == 2) out.push_back(node);
        return s;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(v) {
  const r = A.mkTree(v), C = {}, D = {}; A.step('Write each subtree as text; # is a missing child.', A.tree('tree', r)); const t = n => { if (!n) return '#'; const s = `${n.val}(${t(n.left)},${t(n.right)})`; C[s] = (C[s] || 0) + 1; if (C[s] === 2) D[n.id] = 'ok'; A.step(`Node ${n.val}: ${s}${C[s] > 1 ? `, seen ${C[s]} times` : ''}.`, A.tree('tree', r, { hl: { ...D, [n.id]: C[s] > 1 ? 'ok' : 'cur' } }), A.map('count', C, { hl: s })); return s; }; t(r); A.step('The green nodes are duplicates.', A.tree('tree', r, { hl: D }));
}
A.scenario('Two duplicate kinds', '7 nodes', () => run([1, 2, 3, 4, null, 2, 4, null, null, 4]));
""",
        ),
        dict(
            name='Number each kind of subtree',
            idea='A subtree is described by its value and the numbers of its children, so keys stay short.',
            approach=r"""
**Identifiers.** Process the children first. The triple of left number, value and right number describes the subtree completely; a new triple gets the next free number, 0 means no child. Count each number and report the subtree when the count becomes 2.

* Time: **O(n)** — one short key per node.
* Space: **O(n)** — map, counts and recursion.
""",
            code=r"""
class DuplicateSubtrees {
    MyHashMap<std::string, int> numbers;
    MyHashMap<int, int> count;
    std::vector<TreeNode*> out;

public:
    std::vector<TreeNode*> findDuplicateSubtrees(TreeNode* root) {
        numbers = {};
        count = {};
        out = {};
        number(root);
        return out;
    }

private:
    int number(TreeNode* node) {
        if (node == nullptr) return 0;
        std::string key = std::to_string(number(node->left)) + "," + std::to_string(node->val) + "," +
                          std::to_string(number(node->right));
        numbers.putIfAbsent(key, static_cast<int>(numbers.size()) + 1);
        int id = numbers.at(key);
        if ((++count[id]) == 2) out.push_back(node);
        return id;
    }
};
""",
            trace=r"""
function run(v) {
  const r = A.mkTree(v), N = {}, C = {}, D = {}; const id = n => { if (!n) return 0; const k = `${id(n.left)},${n.val},${id(n.right)}`, w = N[k] === undefined; if (w) N[k] = Object.keys(N).length + 1; C[N[k]] = (C[N[k]] || 0) + 1; const t = C[N[k]]; if (t === 2) D[n.id] = 'ok'; A.step(w ? `Node ${n.val}: key ${k} is new and gets number ${N[k]}.` : `Node ${n.val}: key ${k} is number ${N[k]} again${t === 2 ? ', a duplicate' : ''}.`, A.tree('tree', r, { hl: { ...D, [n.id]: w ? 'cur' : 'ok' } }), A.map('key (left, value, right): number', N, { hl: k })); return N[k]; }; A.step('Give equal subtrees the same number, starting at the leaves.', A.tree('tree', r)); id(r); A.step(`${Object.keys(D).length} kind${Object.keys(D).length === 1 ? '' : 's'} of subtree occur${Object.keys(D).length === 1 ? 's' : ''} twice or more.`, A.tree('tree', r, { hl: D }));
}
A.scenario('Two duplicate kinds', '7 nodes', () => run([1, 2, 3, 4, null, 2, 4, null, null, 4]));
A.scenario('Equal halves', '5 nodes', () => run([2, 2, 2, 3, null, 3, null]));
""",
        ),
    ],
)
