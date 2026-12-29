#include "../src/binary_list_to_integer.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static BinaryListToInteger solution;

TEST(examples) {
    expectEqual(5, solution.getDecimalValue(ListNode::of({1, 0, 1})));
    expectEqual(0, solution.getDecimalValue(ListNode::of({0})));
    expectEqual(18880, solution.getDecimalValue(ListNode::of({1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0})));
}
