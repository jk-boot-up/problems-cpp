#include "../src/reorder_routes.hpp"

#include "check.hpp"

static ReorderRoutes solution;

TEST(examples) {
    expectEqual(3, solution.minReorder(6, {{0, 1}, {1, 3}, {2, 3}, {4, 0}, {4, 5}}));
    expectEqual(2, solution.minReorder(5, {{1, 0}, {1, 2}, {3, 2}, {3, 4}}));
    expectEqual(0, solution.minReorder(3, {{1, 0}, {2, 0}}));
}
