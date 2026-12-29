#include "../src/three_sum.hpp"

#include <set>
#include <vector>

#include "check.hpp"

static ThreeSum solution;

TEST(example1) {
    expectEqual(std::set<std::vector<int>>{{-1, -1, 2}, {-1, 0, 1}}, asSet(solution.threeSum({-1, 0, 1, 2, -1, -4})));
}

TEST(none) { expectEqual({}, solution.threeSum({0, 1, 1})); }

TEST(zeros) { expectEqual({{0, 0, 0}}, solution.threeSum({0, 0, 0, 0})); }
