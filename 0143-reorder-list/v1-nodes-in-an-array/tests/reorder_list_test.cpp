#include "../src/reorder_list.hpp"

#include <vector>

#include "../src/list_node.hpp"
#include "check.hpp"

static ReorderList solution;

static std::vector<int> reorder(const std::vector<int>& v) {
    ListNode* head = ListNode::of(v);
    solution.reorderList(head);
    return ListNode::toArray(head);
}

TEST(examples) {
    expectEqual({1, 4, 2, 3}, reorder({1, 2, 3, 4}));
    expectEqual({1, 5, 2, 4, 3}, reorder({1, 2, 3, 4, 5}));
    expectEqual({1}, reorder({1}));
}
