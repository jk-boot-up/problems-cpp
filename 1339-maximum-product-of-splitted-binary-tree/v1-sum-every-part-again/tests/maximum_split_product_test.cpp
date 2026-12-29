#include "../src/maximum_split_product.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static MaximumSplitProduct solution;

TEST(examples) {
    expectEqual(110, solution.maxProduct(TreeNode::of({1, 2, 3, 4, 5, 6})));
    expectEqual(90, solution.maxProduct(TreeNode::of({1, null, 2, 3, 4, null, null, 5, 6})));
    expectEqual(1, solution.maxProduct(TreeNode::of({1, 1})));
}
