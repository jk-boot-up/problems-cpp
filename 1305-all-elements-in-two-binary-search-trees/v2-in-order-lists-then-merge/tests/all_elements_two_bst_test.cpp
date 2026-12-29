#include "../src/all_elements_two_bst.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static AllElementsTwoBST solution;

TEST(examples) {
    expectEqual({0, 1, 1, 2, 3, 4}, solution.getAllElements(TreeNode::of({2, 1, 4}), TreeNode::of({1, 0, 3})));
    expectEqual({1, 1, 8, 8}, solution.getAllElements(TreeNode::of({1, null, 8}), TreeNode::of({8, 1})));
    expectEqual({5}, solution.getAllElements(nullptr, TreeNode::of({5})));
    expectEqual({}, solution.getAllElements(nullptr, nullptr));
}
