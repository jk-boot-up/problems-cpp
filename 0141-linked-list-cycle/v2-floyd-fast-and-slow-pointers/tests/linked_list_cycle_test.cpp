#include "../src/linked_list_cycle.hpp"

#include <iterator>
#include <vector>

#include "../src/list_node.hpp"
#include "check.hpp"

static LinkedListCycle solution;

/** Builds a list whose tail points back to the node at index pos (pos = -1: no cycle). */
static ListNode* withCycle(int pos, const std::vector<int>& values) {
    std::vector<ListNode*> nodes(values.size());
    for (int i = 0; i < std::ssize(values); ++i) nodes[i] = new ListNode(values[i]);
    for (int i = 0; i + 1 < std::ssize(values); ++i) nodes[i]->next = nodes[i + 1];
    if (pos >= 0) nodes[std::ssize(values) - 1]->next = nodes[pos];
    return nodes[0];
}

TEST(cycle) { expectTrue(solution.hasCycle(withCycle(1, {3, 2, 0, -4}))); }

TEST(selfLoop) { expectTrue(solution.hasCycle(withCycle(0, {1}))); }

TEST(noCycle) {
    expectFalse(solution.hasCycle(ListNode::of({1, 2})));
    expectFalse(solution.hasCycle(nullptr));
}
