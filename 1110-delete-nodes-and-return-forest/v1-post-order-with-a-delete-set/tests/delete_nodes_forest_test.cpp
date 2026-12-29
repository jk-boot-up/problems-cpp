#include "../src/delete_nodes_forest.hpp"

#include <optional>
#include <set>
#include <vector>

#include "../src/tree_node.hpp"
#include "check.hpp"

static DeleteNodesForest solution;

/** The trees of the forest in level-order notation. */
static std::set<std::vector<std::optional<int>>> shapes(const std::vector<TreeNode*>& roots) {
    std::set<std::vector<std::optional<int>>> out;
    for (TreeNode* root : roots) out.insert(TreeNode::toList(root));
    return out;
}

TEST(examples) {
    expectEqual({{1, 2, null, 4}, {6}, {7}}, shapes(solution.delNodes(TreeNode::of({1, 2, 3, 4, 5, 6, 7}), {3, 5})));
    expectEqual({{1, 2, 4}}, shapes(solution.delNodes(TreeNode::of({1, 2, 4, null, 3}), {3})));
    expectEqual({{2}, {3}}, shapes(solution.delNodes(TreeNode::of({1, 2, 3}), {1})));
}
