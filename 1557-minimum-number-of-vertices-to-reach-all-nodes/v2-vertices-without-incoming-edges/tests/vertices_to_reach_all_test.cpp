#include "../src/vertices_to_reach_all.hpp"

#include "check.hpp"

static VerticesToReachAll solution;

TEST(examples) {
    expectEqual({0, 3}, solution.findSmallestSetOfVertices(6, {{0, 1}, {0, 2}, {2, 5}, {3, 4}, {4, 2}}));
    expectEqual({0, 2, 3}, solution.findSmallestSetOfVertices(5, {{0, 1}, {2, 1}, {3, 1}, {1, 4}, {2, 4}}));
}
