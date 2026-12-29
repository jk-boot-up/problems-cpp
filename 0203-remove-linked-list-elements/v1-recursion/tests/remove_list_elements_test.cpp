#include "../src/remove_list_elements.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static RemoveListElements solution;

TEST(examples) {
    expectEqual({1, 2, 3, 4, 5}, ListNode::toArray(solution.removeElements(ListNode::of({1, 2, 6, 3, 4, 5, 6}), 6)));
    expectTrue(solution.removeElements(nullptr, 1) == nullptr);
    expectTrue(solution.removeElements(ListNode::of({7, 7, 7, 7}), 7) == nullptr);
    expectEqual({2}, ListNode::toArray(solution.removeElements(ListNode::of({1, 2}), 1)));
}
