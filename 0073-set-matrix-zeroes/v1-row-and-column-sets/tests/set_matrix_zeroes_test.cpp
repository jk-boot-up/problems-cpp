#include "../src/set_matrix_zeroes.hpp"

#include <vector>

#include "check.hpp"

static SetMatrixZeroes solution;

TEST(centreZero) {
    std::vector<std::vector<int>> m = {{1, 1, 1}, {1, 0, 1}, {1, 1, 1}};
    solution.setZeroes(m);
    expectEqual({{1, 0, 1}, {0, 0, 0}, {1, 0, 1}}, m);
}

TEST(zerosInFirstRow) {
    std::vector<std::vector<int>> m = {{0, 1, 2, 0}, {3, 4, 5, 2}, {1, 3, 1, 5}};
    solution.setZeroes(m);
    expectEqual({{0, 0, 0, 0}, {0, 4, 5, 0}, {0, 3, 1, 0}}, m);
}

TEST(zeroInFirstColumnOnly) {
    std::vector<std::vector<int>> m = {{1, 2}, {0, 3}};
    solution.setZeroes(m);
    expectEqual({{0, 2}, {0, 0}}, m);
}
