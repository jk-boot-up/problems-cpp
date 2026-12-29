#include "../src/robot_money.hpp"

#include "check.hpp"

static RobotMoney solution;

TEST(examples) {
    expectEqual(8, solution.maximumAmount({{0, 1, -1}, {1, -2, 3}, {2, -3, 4}}));
    expectEqual(40, solution.maximumAmount({{10, 10, 10}, {10, 10, 10}}));
    expectEqual(0, solution.maximumAmount({{-5}}));
    expectEqual(-3, solution.maximumAmount({{-5, -3, -4}}));
}
