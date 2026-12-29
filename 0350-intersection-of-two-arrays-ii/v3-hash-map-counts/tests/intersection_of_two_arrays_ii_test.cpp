#include "../src/intersection_of_two_arrays_ii.hpp"

#include <algorithm>
#include <vector>

#include "check.hpp"

static IntersectionOfTwoArraysII solution;

TEST(examples) {
    expectEqual({2, 2}, solution.intersect({1, 2, 2, 1}, {2, 2}));
    std::vector<int> r = solution.intersect({4, 9, 5}, {9, 4, 9, 8, 4});
    std::sort(r.begin(), r.end());
    expectEqual({4, 9}, r);
}
