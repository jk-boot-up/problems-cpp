#include "../src/ones_and_zeroes.hpp"

#include "check.hpp"

static OnesAndZeroes solution;

TEST(examples) {
    expectEqual(4, solution.findMaxForm({"10", "0001", "111001", "1", "0"}, 5, 3));
    expectEqual(2, solution.findMaxForm({"10", "0", "1"}, 1, 1));
    expectEqual(0, solution.findMaxForm({"000"}, 1, 1));
}
