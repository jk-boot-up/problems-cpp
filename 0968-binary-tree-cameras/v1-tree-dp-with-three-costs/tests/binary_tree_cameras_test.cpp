#include "../src/binary_tree_cameras.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static BinaryTreeCameras solution;

TEST(examples) {
    expectEqual(1, solution.minCameraCover(TreeNode::of({0, 0, null, 0, 0})));
    expectEqual(2, solution.minCameraCover(TreeNode::of({0, 0, null, 0, null, 0, null, null, 0})));
    expectEqual(1, solution.minCameraCover(TreeNode::of({0})));
    expectEqual(2, solution.minCameraCover(TreeNode::of({0, 0, 0, 0, 0, 0, 0})));
}
