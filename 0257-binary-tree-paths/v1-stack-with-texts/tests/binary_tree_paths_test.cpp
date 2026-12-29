#include "../src/binary_tree_paths.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static BinaryTreePaths solution;

TEST(examples) {
    expectEqual({"1->2->5", "1->3"}, solution.binaryTreePaths(TreeNode::of({1, 2, 3, null, 5})));
    expectEqual({"1"}, solution.binaryTreePaths(TreeNode::of({1})));
    expectEqual({"-1->-2"}, solution.binaryTreePaths(TreeNode::of({-1, -2})));
}
