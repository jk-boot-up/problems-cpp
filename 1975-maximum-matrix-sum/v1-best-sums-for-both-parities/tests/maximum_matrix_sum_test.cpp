#include "../src/maximum_matrix_sum.hpp"

#include "check.hpp"

static MaximumMatrixSum solution;

TEST(examples) {
    expectEqual(4LL, solution.maxMatrixSum({{1, -1}, {-1, 1}}));
    expectEqual(16LL, solution.maxMatrixSum({{1, 2, 3}, {-1, -2, -3}, {1, 2, 3}}));
    expectEqual(6LL, solution.maxMatrixSum({{-1, 0}, {2, 3}}));
}
