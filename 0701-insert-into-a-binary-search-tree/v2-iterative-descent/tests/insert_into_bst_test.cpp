#include "../src/insert_into_bst.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static InsertIntoBST solution;

TEST(examples) {
    expectEqual({4, 2, 7, 1, 3, 5}, TreeNode::toList(solution.insertIntoBST(TreeNode::of({4, 2, 7, 1, 3}), 5)));
    expectEqual({5}, TreeNode::toList(solution.insertIntoBST(nullptr, 5)));
}
