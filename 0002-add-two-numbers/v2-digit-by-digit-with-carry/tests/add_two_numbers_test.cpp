#include "../src/add_two_numbers.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static AddTwoNumbers solution;

TEST(example1) {
    expectEqual({7, 0, 8}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({2, 4, 3}), ListNode::of({5, 6, 4}))));
}

TEST(zeros) { expectEqual({0}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({0}), ListNode::of({0})))); }

TEST(carryOut) {
    expectEqual({8, 9, 0, 0, 1},
                ListNode::toArray(solution.addTwoNumbers(ListNode::of({9, 9, 9, 9}), ListNode::of({9, 9}))));
}
