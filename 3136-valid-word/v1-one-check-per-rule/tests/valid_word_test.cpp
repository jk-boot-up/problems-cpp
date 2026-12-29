#include "../src/valid_word.hpp"

#include "check.hpp"

static ValidWord solution;

TEST(examples) {
    expectTrue(solution.isValid("234Adas"));
    expectFalse(solution.isValid("b3"));
    expectFalse(solution.isValid("a3$e"));
    expectFalse(solution.isValid("aei"));
    expectFalse(solution.isValid("123"));
    expectTrue(solution.isValid("UuE6b"));
}
