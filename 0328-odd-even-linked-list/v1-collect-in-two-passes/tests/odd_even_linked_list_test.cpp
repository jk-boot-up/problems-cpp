#include "../src/odd_even_linked_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static OddEvenLinkedList solution;

TEST(examples) {
    expectEqual({1, 3, 5, 2, 4}, ListNode::toArray(solution.oddEvenList(ListNode::of({1, 2, 3, 4, 5}))));
    expectEqual({2, 3, 6, 7, 1, 5, 4}, ListNode::toArray(solution.oddEvenList(ListNode::of({2, 1, 3, 5, 6, 4, 7}))));
    expectTrue(solution.oddEvenList(nullptr) == nullptr);
}
