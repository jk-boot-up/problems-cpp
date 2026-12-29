#include "../src/remove_digit.hpp"

#include "check.hpp"

static RemoveDigit solution;

TEST(examples) {
    expectEqual("12", solution.removeDigit("123", '3'));
    expectEqual("231", solution.removeDigit("1231", '1'));
    expectEqual("51", solution.removeDigit("551", '5'));
    expectEqual("7353", solution.removeDigit("73535", '5'));
}
