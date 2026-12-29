"""987. Vertical Order Traversal of a Binary Tree"""

PROBLEM = dict(
    num=987,
    slug='vertical-order-traversal-of-a-binary-tree',
    title='Vertical Order Traversal of a Binary Tree',
    diff='Hard',
    topic='Binary Tree DFS',
    spec=r"""
The root is at `(row 0, col 0)`; children are at `(row + 1, col - 1)` and `(row + 1, col + 1)`. Return the values column by column from left to right, each column from top
to bottom; nodes in the same place are ordered by value.

**Example**
```
[3,9,20,null,null,15,7] → [[9],[3,15],[20],[7]]
[1,2,3,4,5,6,7]         → [[4],[2],[1,5,6],[3],[7]]
```

**Constraints**
* `1 <= number of nodes <= 1000`
""",
    test=r"""
static VerticalTraversal solution;

TEST(examples) {
    expectEqual({{9}, {3, 15}, {20}, {7}}, solution.verticalTraversal(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectEqual({{4}, {2}, {1, 5, 6}, {3}, {7}}, solution.verticalTraversal(TreeNode::of({1, 2, 3, 4, 5, 6, 7})));
    expectEqual({{4}, {2}, {1, 5, 6}, {3}, {7}}, solution.verticalTraversal(TreeNode::of({1, 2, 3, 4, 6, 5, 7})));
}
""",
    versions=[
        dict(
            name='Nested sorted maps',
            idea='Insert each value into a map from column to row to a heap of values.',
            approach=r"""
**Let the containers sort.** A `std::map` of columns holds `std::map`s of rows, each with a priority queue for values in the same place. Reading everything in order gives the
answer.

* Time: **O(n log n)** — a few logarithmic inserts per node.
* Space: **O(n)** — the maps.
""",
            code=r"""
class VerticalTraversal {
    using MinHeap = std::priority_queue<int, std::vector<int>, std::greater<>>;
    using Columns = std::map<int, std::map<int, MinHeap>>;  // column -> row -> values

public:
    std::vector<std::vector<int>> verticalTraversal(TreeNode* root) {
        Columns columns;
        fill(root, 0, 0, columns);
        std::vector<std::vector<int>> out;
        for (auto& [col, rows] : columns) {
            std::vector<int> column;
            for (auto& [row, cell] : rows) {
                for (; !cell.empty(); cell.pop()) column.push_back(cell.top());
            }
            out.push_back(std::move(column));
        }
        return out;
    }

private:
    void fill(TreeNode* n, int row, int col, Columns& columns) {
        if (n == nullptr) return;
        columns[col][row].push(n->val);
        fill(n->left, row + 1, col - 1, columns);
        fill(n->right, row + 1, col + 1, columns);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), g = {}; const V = () => A.map('column → {row: values}', Object.fromEntries(Object.keys(g).map(Number).sort((a, b) => a - b).map(k => [`col ${k}`, g[k]])));
  A.step('Each column has a sorted map of rows.', A.tree('tree', root));
  (function f(n, r, k) { if (!n) return; ((g[k] ||= {})[r] ||= []).push(n.val); g[k][r].sort((a, b) => a - b); A.step(`Put ${n.val} into column ${k}, row ${r}.`, A.tree('tree', root, { hl: { [n.id]: 'cur' } }), V()); f(n.left, r + 1, k - 1); f(n.right, r + 1, k + 1); })(root, 0, 0);
  A.step('Read the maps from left to right and top to bottom.', V());
}
A.scenario('Two nodes in one place', '[1,2,3,4,6,5,7]', () => run([1, 2, 3, 4, 6, 5, 7]));
""",
        ),
        dict(
            name='DFS coordinates, then sort',
            idea='Give every node a column, row and value, sort by those three, and cut the list where the column changes.',
            approach=r"""
**Sort by position.** A depth-first walk records `(col, row, val)` for every node. Sorting by these three keys gives exactly the requested order; start a new list whenever the
column changes.

* Time: **O(n log n)** — sorting all nodes.
* Space: **O(n)** — the records.
""",
            code=r"""
class VerticalTraversal {
public:
    std::vector<std::vector<int>> verticalTraversal(TreeNode* root) {
        std::vector<std::vector<int>> cells;
        collect(root, 0, 0, cells);
        std::stable_sort(cells.begin(), cells.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] != b[1] ? a[1] < b[1] : a[2] < b[2];
        });
        std::vector<std::vector<int>> columns;
        int col = INT_MIN;
        for (const std::vector<int>& c : cells) {
            if (c[0] != col) {
                col = c[0];
                columns.emplace_back();
            }
            columns.back().push_back(c[2]);
        }
        return columns;
    }

private:
    void collect(TreeNode* node, int row, int col, std::vector<std::vector<int>>& cells) {
        if (node == nullptr) return;
        cells.push_back({col, row, node->val});
        collect(node->left, row + 1, col - 1, cells);
        collect(node->right, row + 1, col + 1, cells);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), c = [], hl = {}; A.step('Walk the tree and note the position of every node.', A.tree('tree', root));
  (function f(n, r, k) { if (!n) return; c.push([k, r, n.val]); hl[n.id] = 'cur'; A.step(`${n.val} is in column ${k}, row ${r}.`, A.tree('tree', root, { hl }), A.arr('(col, row, value)', c.map(x => `(${x})`), { noIdx: true })); hl[n.id] = 'sel'; f(n.left, r + 1, k - 1); f(n.right, r + 1, k + 1); })(root, 0, 0);
  c.sort((a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2]); A.step('Sort by column, then row, then value.', A.arr('(col, row, value)', c.map(x => `(${x})`), { noIdx: true }));
  const g = {}; c.forEach(x => (g[x[0]] ||= []).push(x[2])); const K = Object.keys(g).map(Number).sort((a, b) => a - b); A.step('Cut wherever the column changes.', A.grid('columns', K.map(k => [`col ${k}:`, ...g[k]])));
}
A.scenario('Small tree', '[3,9,20,null,null,15,7]', () => run([3, 9, 20, null, null, 15, 7]));
A.scenario('Two nodes in one place', '[1,2,3,4,6,5,7]', () => run([1, 2, 3, 4, 6, 5, 7]));
""",
        ),
    ],
)
