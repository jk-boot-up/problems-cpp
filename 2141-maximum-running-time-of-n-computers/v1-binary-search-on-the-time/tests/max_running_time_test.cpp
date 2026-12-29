#include "../src/max_running_time.hpp"

#include "check.hpp"

static MaxRunningTime solution;

TEST(examples) {
    expectEqual(4LL, solution.maxRunTime(2, {3, 3, 3}));
    expectEqual(2LL, solution.maxRunTime(2, {1, 1, 1, 1}));
    expectEqual(8LL, solution.maxRunTime(3, {10, 10, 3, 5}));
    expectEqual(43LL, solution.maxRunTime(1, {10, 10, 3, 5, 15}));
    expectEqual(1000000000LL, solution.maxRunTime(1, {1000000000}));
}
