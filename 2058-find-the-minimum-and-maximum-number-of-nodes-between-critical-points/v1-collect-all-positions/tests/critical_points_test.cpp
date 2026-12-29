#include "../src/critical_points.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static CriticalPoints solution;

TEST(examples) {
    expectEqual({-1, -1}, solution.nodesBetweenCriticalPoints(ListNode::of({3, 1})));
    expectEqual({1, 3}, solution.nodesBetweenCriticalPoints(ListNode::of({5, 3, 1, 2, 5, 1, 2})));
    expectEqual({3, 3}, solution.nodesBetweenCriticalPoints(ListNode::of({1, 3, 2, 2, 3, 2, 2, 2, 7})));
    expectEqual({-1, -1}, solution.nodesBetweenCriticalPoints(ListNode::of({1, 3, 2})));
}
