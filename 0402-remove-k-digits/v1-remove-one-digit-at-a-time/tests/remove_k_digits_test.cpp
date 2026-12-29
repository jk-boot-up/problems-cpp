#include "../src/remove_k_digits.hpp"

#include <string>

#include "check.hpp"

static RemoveKDigits solution;

static void smallest(const std::string& num, int k, const std::string& expected) {
    expectEqual(expected, solution.removeKdigits(num, k));
}

TEST(smallestTable) {
    smallest("1432219", 3, "1219");
    smallest("10200", 1, "200");
    smallest("10", 2, "0");
    smallest("112", 1, "11");
    smallest("9", 1, "0");
    smallest("123456", 3, "123");
    smallest("100", 1, "0");
    smallest("5337", 2, "33");
}
