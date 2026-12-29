#include "../src/invert_binary_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static InvertBinaryTree solution;

TEST(full) {
    expectEqual({4, 7, 2, 9, 6, 3, 1}, TreeNode::toList(solution.invertTree(TreeNode::of({4, 2, 7, 1, 3, 6, 9}))));
}

TEST(small) { expectEqual({2, 3, 1}, TreeNode::toList(solution.invertTree(TreeNode::of({2, 1, 3})))); }

TEST(empty) { expectTrue(solution.invertTree(nullptr) == nullptr); }
