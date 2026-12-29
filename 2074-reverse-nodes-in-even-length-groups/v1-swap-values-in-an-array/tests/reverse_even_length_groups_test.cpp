#include "../src/reverse_even_length_groups.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static ReverseEvenLengthGroups solution;

TEST(examples) {
    expectEqual({5, 6, 2, 3, 9, 1, 4, 8, 3, 7},
                ListNode::toArray(solution.reverseEvenLengthGroups(ListNode::of({5, 2, 6, 3, 9, 1, 7, 3, 8, 4}))));
    expectEqual({1, 0, 1, 6}, ListNode::toArray(solution.reverseEvenLengthGroups(ListNode::of({1, 1, 0, 6}))));
    expectEqual({1, 0, 1, 5, 6}, ListNode::toArray(solution.reverseEvenLengthGroups(ListNode::of({1, 1, 0, 6, 5}))));
    expectEqual({2, 1}, ListNode::toArray(solution.reverseEvenLengthGroups(ListNode::of({2, 1}))));
}
