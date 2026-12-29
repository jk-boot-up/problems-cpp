#include "../src/daily_temperatures.hpp"

#include "check.hpp"

static DailyTemperatures solution;

TEST(examples) {
    expectEqual({1, 1, 4, 2, 1, 1, 0, 0}, solution.dailyTemperatures({73, 74, 75, 71, 69, 72, 76, 73}));
    expectEqual({1, 1, 1, 0}, solution.dailyTemperatures({30, 40, 50, 60}));
}
