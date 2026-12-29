#include "../src/nary_max_depth.hpp"

#include <vector>

#include "check.hpp"

static NaryMaxDepth solution;

static NaryMaxDepth::Node* n(int v, const std::vector<NaryMaxDepth::Node*>& kids) {
    return new NaryMaxDepth::Node(v, kids);
}

TEST(examples) {
    expectEqual(3, solution.maxDepth(n(1, {n(3, {n(5, {}), n(6, {})}), n(2, {}), n(4, {})})));
    expectEqual(0, solution.maxDepth(nullptr));
    expectEqual(1, solution.maxDepth(n(1, {})));
    expectEqual(5, solution.maxDepth(n(1, {n(2, {}), n(3, {n(6, {}), n(7, {n(11, {n(14, {})})})}),
                                           n(4, {n(8, {n(12, {})})}), n(5, {n(9, {n(13, {})}), n(10, {})})})));
}
