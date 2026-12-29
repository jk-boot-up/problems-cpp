#include "../src/peak_in_grid.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

static PeakInGrid solution;

static void check(const std::vector<std::vector<int>>& m) {
    std::vector<int> p = solution.findPeakGrid(m);
    int r = p[0], c = p[1], x = m[r][c];
    expectTrue(r == 0 || m[r - 1][c] < x);
    expectTrue(c == 0 || m[r][c - 1] < x);
    expectTrue(r == std::ssize(m) - 1 || m[r + 1][c] < x);
    expectTrue(c == std::ssize(m[0]) - 1 || m[r][c + 1] < x);
}

TEST(examples) {
    check({{1, 4}, {3, 2}});
    check({{10, 20, 15}, {21, 30, 14}, {7, 16, 32}});
    check({{5}});
    check({{1, 2, 3, 4, 5}, {2, 3, 4, 5, 6}});
    check({{9, 1, 2, 3}, {8, 7, 6, 4}, {1, 2, 5, 3}});
}
