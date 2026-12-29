#include "../src/to_hex.hpp"

#include <climits>

#include "check.hpp"

static ToHex solution;

TEST(examples) {
    expectEqual("1a", solution.toHex(26));
    expectEqual("ffffffff", solution.toHex(-1));
    expectEqual("0", solution.toHex(0));
    expectEqual("80000000", solution.toHex(INT_MIN));
}
