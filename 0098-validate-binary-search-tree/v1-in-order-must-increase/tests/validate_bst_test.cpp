#include "../src/validate_bst.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static ValidateBST solution;

TEST(valid) { expectTrue(solution.isValidBST(TreeNode::of({2, 1, 3}))); }

TEST(deepViolation) {
    expectFalse(solution.isValidBST(TreeNode::of({5, 1, 4, null, null, 3, 6})));
    expectFalse(solution.isValidBST(TreeNode::of({5, 4, 6, null, null, 3, 7})));
}

TEST(duplicatesAndExtremes) {
    expectFalse(solution.isValidBST(TreeNode::of({2, 2, 2})));
    expectTrue(solution.isValidBST(TreeNode::of({2147483647})));
}
