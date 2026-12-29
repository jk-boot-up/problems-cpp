#include "../src/tree_directions.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static TreeDirections solution;

TEST(examples) {
    expectEqual("UURL", solution.getDirections(TreeNode::of({5, 1, 2, 3, null, 6, 4}), 3, 6));
    expectEqual("L", solution.getDirections(TreeNode::of({2, 1}), 2, 1));
    expectEqual("U", solution.getDirections(TreeNode::of({2, 1}), 1, 2));
    expectEqual("UR", solution.getDirections(TreeNode::of({1, 2, 3}), 2, 3));
}
