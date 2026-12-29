#include "../src/strong_password.hpp"

#include "check.hpp"

static StrongPassword solution;

TEST(examples) {
    expectEqual(5, solution.strongPasswordChecker("a"));
    expectEqual(3, solution.strongPasswordChecker("aA1"));
    expectEqual(0, solution.strongPasswordChecker("1337C0d3"));
    expectEqual(2, solution.strongPasswordChecker("aaa111"));
    expectEqual(8, solution.strongPasswordChecker("bbaaaaaaaaaaaaaaacccccc"));
}
