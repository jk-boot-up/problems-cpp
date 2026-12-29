#include "../src/push_dominoes.hpp"

#include "check.hpp"

static PushDominoes solution;

TEST(examples) {
    expectEqual("RR.L", solution.pushDominoes("RR.L"));
    expectEqual("LL.RR.LLRRLL..", solution.pushDominoes(".L.R...LR..L.."));
    expectEqual("...", solution.pushDominoes("..."));
    expectEqual("RRR", solution.pushDominoes("R.."));
}
