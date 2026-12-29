#include "../src/minimum_time_difference.hpp"

#include "check.hpp"

static MinimumTimeDifference solution;

TEST(examples) {
    expectEqual(1, solution.findMinDifference({"23:59", "00:00"}));
    expectEqual(0, solution.findMinDifference({"00:00", "23:59", "00:00"}));
    expectEqual(147, solution.findMinDifference({"05:31", "22:08", "00:35"}));
    expectEqual(720, solution.findMinDifference({"12:00", "00:00"}));
}
