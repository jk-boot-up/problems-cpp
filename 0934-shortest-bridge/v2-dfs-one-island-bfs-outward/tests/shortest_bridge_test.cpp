#include "../src/shortest_bridge.hpp"

#include "check.hpp"

static ShortestBridge solution;

TEST(examples) {
    expectEqual(1, solution.shortestBridge({{0, 1}, {1, 0}}));
    expectEqual(2, solution.shortestBridge({{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}));
    expectEqual(1, solution.shortestBridge(
                       {{1, 1, 1, 1, 1}, {1, 0, 0, 0, 1}, {1, 0, 1, 0, 1}, {1, 0, 0, 0, 1}, {1, 1, 1, 1, 1}}));
    expectEqual(3, solution.shortestBridge({{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 1, 0}, {0, 0, 1, 1}}));
}
