#include "../src/multiply_strings.hpp"

#include <string>

#include "check.hpp"

static MultiplyStrings solution;

static void multiplies(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.multiply(a, b));
}

TEST(multipliesTable) {
    multiplies("2", "3", "6");
    multiplies("123", "456", "56088");
    multiplies("0", "52", "0");
    multiplies("999", "999", "998001");
}
