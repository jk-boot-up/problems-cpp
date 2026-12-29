#include "../src/linked_list_cycle_ii.hpp"

#include <iterator>
#include <vector>

#include "../src/list_node.hpp"
#include "check.hpp"

static LinkedListCycleII solution;

static std::vector<ListNode*> build(int pos, const std::vector<int>& values) {
    std::vector<ListNode*> nodes(values.size());
    for (int i = 0; i < std::ssize(values); ++i) nodes[i] = new ListNode(values[i]);
    for (int i = 0; i + 1 < std::ssize(values); ++i) nodes[i]->next = nodes[i + 1];
    if (pos >= 0) nodes[std::ssize(values) - 1]->next = nodes[pos];
    return nodes;
}

TEST(cycle) {
    std::vector<ListNode*> n = build(1, {3, 2, 0, -4});
    expectTrue(n[1] == solution.detectCycle(n[0]));
    std::vector<ListNode*> m = build(0, {1, 2});
    expectTrue(m[0] == solution.detectCycle(m[0]));
}

TEST(noCycle) { expectTrue(solution.detectCycle(build(-1, {1, 2, 3})[0]) == nullptr); }
