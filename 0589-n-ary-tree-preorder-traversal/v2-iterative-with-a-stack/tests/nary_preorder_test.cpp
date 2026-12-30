#include "../src/nary_preorder.hpp"

#include <deque>
#include <vector>

#include "check.hpp"

static NaryPreorder solution;

/* The nodes live here, so nobody has to delete them; a deque never moves its elements. */
static std::deque<NaryPreorder::Node> nodes;

static NaryPreorder::Node* n(int v, const std::vector<NaryPreorder::Node*>& kids) {
    return &nodes.emplace_back(v, kids);
}

TEST(examples) {
    expectEqual({1, 3, 5, 6, 2, 4}, solution.preorder(n(1, {n(3, {n(5, {}), n(6, {})}), n(2, {}), n(4, {})})));
    expectEqual({}, solution.preorder(nullptr));
    expectEqual({1, 2, 3, 6, 7, 11, 14, 4, 8, 12, 5, 9, 13, 10},
                solution.preorder(n(1, {n(2, {}), n(3, {n(6, {}), n(7, {n(11, {n(14, {})})})}),
                                        n(4, {n(8, {n(12, {})})}), n(5, {n(9, {n(13, {})}), n(10, {})})})));
}
