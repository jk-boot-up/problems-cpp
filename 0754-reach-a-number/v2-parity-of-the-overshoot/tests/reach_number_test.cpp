#include "../src/reach_number.hpp"

#include "check.hpp"

static ReachNumber solution;

TEST(examples) {
    expectEqual(3, solution.reachNumber(2));
    expectEqual(2, solution.reachNumber(3));
    expectEqual(1, solution.reachNumber(-1));
    expectEqual(5, solution.reachNumber(5));
    expectEqual(44723, solution.reachNumber(1000000000));
}
