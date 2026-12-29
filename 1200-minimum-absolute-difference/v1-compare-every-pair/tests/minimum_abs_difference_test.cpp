#include "../src/minimum_abs_difference.hpp"

#include "check.hpp"

static MinimumAbsDifference solution;

TEST(examples) {
    expectEqual({{1, 2}, {2, 3}, {3, 4}}, solution.minimumAbsDifference({4, 2, 1, 3}));
    expectEqual({{1, 3}}, solution.minimumAbsDifference({1, 3, 6, 10, 15}));
    expectEqual({{-14, -10}, {19, 23}, {23, 27}}, solution.minimumAbsDifference({3, 8, -10, 23, 19, -4, -14, 27}));
}
