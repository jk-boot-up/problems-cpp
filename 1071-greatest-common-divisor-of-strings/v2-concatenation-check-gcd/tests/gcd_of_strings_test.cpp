#include "../src/gcd_of_strings.hpp"

#include <string>

#include "check.hpp"

static GcdOfStrings solution;

static void divides(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.gcdOfStrings(a, b));
}

TEST(dividesTable) {
    divides("ABCABC", "ABC", "ABC");
    divides("ABABAB", "ABAB", "AB");
    divides("LEET", "CODE", "");
}
