#include "../src/reshape_matrix.hpp"

#include "check.hpp"

static ReshapeMatrix solution;

TEST(examples) {
    expectEqual({{1, 2, 3, 4}}, solution.matrixReshape({{1, 2}, {3, 4}}, 1, 4));
    expectEqual({{1, 2}, {3, 4}}, solution.matrixReshape({{1, 2}, {3, 4}}, 2, 4));
    expectEqual({{1}, {2}, {3}, {4}}, solution.matrixReshape({{1, 2}, {3, 4}}, 4, 1));
}
