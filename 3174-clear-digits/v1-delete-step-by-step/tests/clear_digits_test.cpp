#include "../src/clear_digits.hpp"

#include "check.hpp"

static ClearDigits solution;

TEST(examples) {
    expectEqual("abc", solution.clearDigits("abc"));
    expectEqual("", solution.clearDigits("cb34"));
    expectEqual("ae", solution.clearDigits("ab1cd23e"));
}
