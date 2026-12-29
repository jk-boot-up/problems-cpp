#include "../src/shortest_path_binary_matrix.hpp"

#include "check.hpp"

static ShortestPathBinaryMatrix solution;

TEST(examples) {
    expectEqual(2, solution.shortestPathBinaryMatrix({{0, 1}, {1, 0}}));
    expectEqual(4, solution.shortestPathBinaryMatrix({{0, 0, 0}, {1, 1, 0}, {1, 1, 0}}));
    expectEqual(-1, solution.shortestPathBinaryMatrix({{1, 0, 0}, {1, 1, 0}, {1, 1, 0}}));
    expectEqual(1, solution.shortestPathBinaryMatrix({{0}}));
    expectEqual(-1, solution.shortestPathBinaryMatrix({{0, 1}, {1, 1}}));
}
