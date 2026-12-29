#include "../src/baseball_game.hpp"

#include "check.hpp"

static BaseballGame solution;

TEST(examples) {
    expectEqual(30, solution.calPoints({"5", "2", "C", "D", "+"}));
    expectEqual(27, solution.calPoints({"5", "-2", "4", "C", "D", "9", "+", "+"}));
    expectEqual(0, solution.calPoints({"1", "C"}));
}
