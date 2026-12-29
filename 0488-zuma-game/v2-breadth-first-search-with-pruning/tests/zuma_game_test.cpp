#include "../src/zuma_game.hpp"

#include "check.hpp"

static ZumaGame solution;

TEST(examples) {
    expectEqual(-1, solution.findMinStep("WRRBBW", "RB"));
    expectEqual(2, solution.findMinStep("WWRRBBWW", "WRBRW"));
    expectEqual(2, solution.findMinStep("G", "GGGGG"));
    expectEqual(2, solution.findMinStep("RRWWRRBBRR", "WB"));
    expectEqual(-1, solution.findMinStep("WWBBWBBWW", "BB"));
}
