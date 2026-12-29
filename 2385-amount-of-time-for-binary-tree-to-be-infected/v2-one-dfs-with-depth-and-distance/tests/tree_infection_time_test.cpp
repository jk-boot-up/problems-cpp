#include "../src/tree_infection_time.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static TreeInfectionTime solution;

TEST(examples) {
    expectEqual(4, solution.amountOfTime(TreeNode::of({1, 5, 3, null, 4, 10, 6, 9, 2}), 3));
    expectEqual(0, solution.amountOfTime(TreeNode::of({1}), 1));
    expectEqual(3, solution.amountOfTime(TreeNode::of({1, 2, null, 3, null, 4}), 4));
    expectEqual(2, solution.amountOfTime(TreeNode::of({1, 2, 3}), 2));
}
