#include "../src/maximum_twin_sum.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static MaximumTwinSum solution;

TEST(examples) {
    expectEqual(6, solution.pairSum(ListNode::of({5, 4, 2, 1})));
    expectEqual(7, solution.pairSum(ListNode::of({4, 2, 2, 3})));
    expectEqual(100001, solution.pairSum(ListNode::of({1, 100000})));
}
