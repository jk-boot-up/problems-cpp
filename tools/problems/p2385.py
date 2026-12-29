"""2385. Amount of Time for Binary Tree to Be Infected"""

PROBLEM = dict(
    num=2385,
    slug='amount-of-time-for-binary-tree-to-be-infected',
    title='Amount of Time for Binary Tree to Be Infected',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
In a binary tree with unique values an infection starts at the node `start`. Every minute it spreads to all neighbours (children and parent). Return the minutes until the whole tree is infected.

**Example**
```
[1,5,3,null,4,10,6,9,2], start = 3 → 4
[1], start = 1                     → 0
```

**Constraints**
* up to `10^5` nodes
""",
    test=r"""
static TreeInfectionTime solution;

TEST(examples) {
    expectEqual(4, solution.amountOfTime(TreeNode::of({1, 5, 3, null, 4, 10, 6, 9, 2}), 3));
    expectEqual(0, solution.amountOfTime(TreeNode::of({1}), 1));
    expectEqual(3, solution.amountOfTime(TreeNode::of({1, 2, null, 3, null, 4}), 4));
    expectEqual(2, solution.amountOfTime(TreeNode::of({1, 2, 3}), 2));
}
""",
    versions=[
        dict(
            name='Turn the tree into a graph and run BFS',
            idea='Add the link to the parent, then spread minute by minute.',
            approach=r"""
**Simulate.** A first walk builds neighbour lists that include parents. BFS from the start then infects one layer per minute.

* Time: **O(n)** — two walks.
* Space: **O(n)** — neighbour lists and queue.
""",
            code=r"""
class TreeInfectionTime {
public:
    int amountOfTime(TreeNode* root, int start) {
        MyHashMap<int, std::vector<int>> next;
        build(root, nullptr, next);
        MyHashSet<int> sick;
        std::vector<int> layer = {start};
        sick.insert(start);
        int minutes = -1;
        while (!layer.empty()) {
            ++minutes;
            std::vector<int> spread;
            for (int x : layer)
                for (int y : next.at(x))
                    if (sick.insert(y)) spread.push_back(y);
            layer = std::move(spread);
        }
        return minutes;
    }

private:
    void build(TreeNode* n, TreeNode* parent, MyHashMap<int, std::vector<int>>& next) {
        if (n == nullptr) return;
        next[n->val] = {};
        if (parent != nullptr) {
            next.at(n->val).push_back(parent->val);
            next.at(parent->val).push_back(n->val);
        }
        build(n->left, n, next);
        build(n->right, n, next);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr, s) {
  const root = A.mkTree(arr), nb = new Map(); let st; (function f(n, p) { if (!n) return; nb.set(n, []); if (p) { nb.get(n).push(p); nb.get(p).push(n); } if (n.val === s) st = n; f(n.left, n); f(n.right, n); })(root, null);
  A.step('Every node can infect its children and its parent.', A.tree('tree', root)); const seen = new Set([st]); let L = [st], m = 0; const V = () => A.tree('tree', root, { hl: { ...Object.fromEntries([...seen].map(n => [n.id, 'bad'])), ...Object.fromEntries(L.map(n => [n.id, 'cur'])) } }); A.step(`Minute 0: node ${s} is infected.`, V(), A.vars({ minute: 0 }));
  for (; ;) { const N = []; L.forEach(x => nb.get(x).forEach(y => { if (!seen.has(y)) { seen.add(y); N.push(y); } })); if (!N.length) break; L = N; m++; A.step(`Minute ${m}: ${N.map(n => n.val).join(', ')}.`, V(), A.vars({ minute: m })); }
  A.step(`Everything is infected after ${m} minutes.`, A.text('Result', m, 'ok'));
}
A.scenario('Start in the middle', 'start = 3', () => run([1, 5, 3, null, 4, 10, 6, 9, 2], 3));
""",
        ),
        dict(
            name='One DFS with depth and distance',
            idea='Each node either knows how far below it the start lies, or how deep its clean subtree is; combine both on the way up.',
            approach=r"""
**Depth or negative distance.** The function returns the depth of a subtree without the start, and a negative number `-(d + 1)` if the start is `d` edges below. At an ancestor of the start, the other subtree of depth `h` is fully infected after `d + 1 + h`
minutes, with `d` measured from the child. At the start itself, the time is its own depth.

* Time: **O(n)** — every node once.
* Space: **O(h)** — recursion depth, the height of the tree.
""",
            code=r"""
class TreeInfectionTime {
    int minutes = 0;

public:
    int amountOfTime(TreeNode* root, int start) {
        minutes = 0;
        walk(root, start);
        return minutes;
    }

private:
    /** Depth of a subtree without the start (0 for null); otherwise -(distance to the start + 1). */
    int walk(TreeNode* node, int start) {
        if (node == nullptr) return 0;
        int l = walk(node->left, start), r = walk(node->right, start);
        if (node->val == start) {
            minutes = std::max(l, r);
            return -1;
        }
        if (l >= 0 && r >= 0) return std::max(l, r) + 1;
        int distance = -std::min(l, r), other = std::max(l, r);
        minutes = std::max(minutes, distance + other);
        return -(distance + 1);
    }
};
""",
            trace=r"""
function run(arr, s) {
  const root = A.mkTree(arr), hl = {}; let ans = 0; A.step(`The infection starts at ${s}. Collect depths and distances from the bottom up.`, A.tree('tree', root));
  const f = n => { if (!n) return 0; const l = f(n.left), r = f(n.right); let o, say; if (n.val === s) { ans = Math.max(l, r); o = -1; say = `The start: everything below it takes ${ans} minutes.`; } else if (l >= 0 && r >= 0) { o = Math.max(l, r) + 1; say = `No infection below ${n.val}: depth ${o}.`; } else { const d = -Math.min(l, r), h = Math.max(l, r); ans = Math.max(ans, d + h); o = -(d + 1); say = `${n.val} is infected after ${d} minute${d > 1 ? 's' : ''}; its other side of depth ${h} is done at ${d + h}.`; } hl[n.id] = 'cur'; A.step(say, A.tree('tree', root, { hl }), A.vars({ minutes: ans })); hl[n.id] = o < 0 ? 'bad' : 'sel'; return o; };
  f(root); A.step(`All infected after ${ans} minutes.`, A.text('Result', ans, 'ok'));
}
A.scenario('Start in the middle', 'start = 3', () => run([1, 5, 3, null, 4, 10, 6, 9, 2], 3));
A.scenario('Start at a leaf', 'start = 9', () => run([1, 5, 3, null, 4, 10, 6, 9, 2], 9));
""",
        ),
    ],
)
