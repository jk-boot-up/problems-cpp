#include "../src/add_two_numbers_ii.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static AddTwoNumbersII solution;

TEST(examples) {
    expectEqual({7, 8, 0, 7},
                ListNode::toArray(solution.addTwoNumbers(ListNode::of({7, 2, 4, 3}), ListNode::of({5, 6, 4}))));
    expectEqual({8, 0, 7}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({2, 4, 3}), ListNode::of({5, 6, 4}))));
    expectEqual({0}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({0}), ListNode::of({0}))));
    expectEqual({1, 0}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({5}), ListNode::of({5}))));
    expectEqual({1, 0, 0, 0}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({9, 9, 9}), ListNode::of({1}))));
}
