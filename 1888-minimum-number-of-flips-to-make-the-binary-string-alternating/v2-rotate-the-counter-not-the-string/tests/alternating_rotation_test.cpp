#include "../src/alternating_rotation.hpp"

#include "check.hpp"

static AlternatingRotation solution;

TEST(examples) {
    expectEqual(2, solution.minFlips("111000"));
    expectEqual(0, solution.minFlips("010"));
    expectEqual(1, solution.minFlips("1110"));
    expectEqual(0, solution.minFlips("01001"));
    expectEqual(0, solution.minFlips("1"));
}
