#include "../src/search_in_bst.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static SearchInBST solution;

TEST(examples) {
    expectEqual({2, 1, 3}, TreeNode::toList(solution.searchBST(TreeNode::of({4, 2, 7, 1, 3}), 2)));
    expectTrue(solution.searchBST(TreeNode::of({4, 2, 7, 1, 3}), 5) == nullptr);
}
