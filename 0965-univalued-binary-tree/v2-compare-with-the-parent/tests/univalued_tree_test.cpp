#include "../src/univalued_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static UnivaluedTree solution;

TEST(examples) {
    expectTrue(solution.isUnivalTree(TreeNode::of({1, 1, 1, 1, 1, null, 1})));
    expectFalse(solution.isUnivalTree(TreeNode::of({2, 2, 2, 5, 2})));
    expectTrue(solution.isUnivalTree(TreeNode::of({3})));
}
