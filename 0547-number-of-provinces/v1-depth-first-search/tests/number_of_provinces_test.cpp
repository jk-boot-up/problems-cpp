#include "../src/number_of_provinces.hpp"

#include "check.hpp"

static NumberOfProvinces solution;

TEST(examples) {
    expectEqual(2, solution.findCircleNum({{1, 1, 0}, {1, 1, 0}, {0, 0, 1}}));
    expectEqual(3, solution.findCircleNum({{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}));
}
