#include "../src/count_good_nodes.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static CountGoodNodes solution;

TEST(examples) {
    expectEqual(4, solution.goodNodes(TreeNode::of({3, 1, 4, 3, null, 1, 5})));
    expectEqual(3, solution.goodNodes(TreeNode::of({3, 3, null, 4, 2})));
    expectEqual(1, solution.goodNodes(TreeNode::of({1})));
}
