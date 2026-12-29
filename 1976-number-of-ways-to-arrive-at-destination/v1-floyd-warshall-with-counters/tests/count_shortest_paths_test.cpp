#include "../src/count_shortest_paths.hpp"

#include "check.hpp"

static CountShortestPaths solution;

TEST(examples) {
    expectEqual(4, solution.countPaths(7, {{0, 6, 7},
                                           {0, 1, 2},
                                           {1, 2, 3},
                                           {1, 3, 3},
                                           {6, 3, 3},
                                           {3, 5, 1},
                                           {6, 5, 1},
                                           {2, 5, 1},
                                           {0, 4, 5},
                                           {4, 6, 2}}));
    expectEqual(1, solution.countPaths(2, {{1, 0, 10}}));
    expectEqual(1, solution.countPaths(1, {}));
    expectEqual(
        2, solution.countPaths(4, {{0, 1, 1000000000}, {0, 2, 1000000000}, {1, 3, 1000000000}, {2, 3, 1000000000}}));
}
