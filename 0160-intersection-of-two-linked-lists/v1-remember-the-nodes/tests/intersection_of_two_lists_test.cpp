#include "../src/intersection_of_two_lists.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static IntersectionOfTwoLists solution;

TEST(shared) {
    ListNode* shared = ListNode::of({8, 4, 5});
    ListNode* a = new ListNode(4, new ListNode(1, shared));
    ListNode* b = new ListNode(5, new ListNode(6, new ListNode(1, shared)));
    expectTrue(shared == solution.getIntersectionNode(a, b));
}

TEST(disjoint) { expectTrue(solution.getIntersectionNode(ListNode::of({2, 6, 4}), ListNode::of({1, 5})) == nullptr); }
