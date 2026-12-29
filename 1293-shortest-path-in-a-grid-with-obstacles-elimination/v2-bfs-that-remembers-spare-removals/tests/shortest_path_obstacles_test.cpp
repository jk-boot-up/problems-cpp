#include "../src/shortest_path_obstacles.hpp"

#include "check.hpp"

static ShortestPathObstacles solution;

TEST(examples) {
    expectEqual(6, solution.shortestPath({{0, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 1}, {0, 0, 0}}, 1));
    expectEqual(-1, solution.shortestPath({{0, 1, 1}, {1, 1, 1}, {1, 0, 0}}, 1));
    expectEqual(0, solution.shortestPath({{0}}, 1));
    expectEqual(10, solution.shortestPath({{0, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 1}, {0, 0, 0}}, 0));
}
