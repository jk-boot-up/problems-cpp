#include "../src/all_binary_codes.hpp"

#include "check.hpp"

static AllBinaryCodes solution;

TEST(examples) {
    expectTrue(solution.hasAllCodes("00110110", 2));
    expectTrue(solution.hasAllCodes("0110", 1));
    expectFalse(solution.hasAllCodes("0110", 2));
    expectFalse(solution.hasAllCodes("0", 20));
    expectFalse(solution.hasAllCodes("0000000000", 3));
}
