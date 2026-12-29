#include "../src/power_grid_maintenance.hpp"

#include "check.hpp"

static PowerGridMaintenance solution;

TEST(examples) {
    expectEqual({3, 2, 3},
                solution.processQueries(5, {{1, 2}, {2, 3}, {3, 4}, {4, 5}}, {{1, 3}, {2, 1}, {1, 1}, {2, 2}, {1, 2}}));
    expectEqual({1, -1}, solution.processQueries(3, {}, {{1, 1}, {2, 1}, {1, 1}}));
    expectEqual({4, 4, -1}, solution.processQueries(4, {{1, 3}, {4, 2}}, {{2, 2}, {1, 2}, {1, 4}, {2, 4}, {1, 2}}));
}
