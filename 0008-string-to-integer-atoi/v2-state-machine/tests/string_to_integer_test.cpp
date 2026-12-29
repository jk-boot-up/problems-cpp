#include "../src/string_to_integer.hpp"

#include <climits>
#include <string>

#include "check.hpp"

static StringToInteger solution;

static void converts(const std::string& s, int expected) { expectEqual(expected, solution.myAtoi(s)); }

TEST(convertsTable) {
    converts("42", 42);
    converts("   -042", -42);
    converts("1337c0d3", 1337);
    converts("0-1", 0);
    converts("words and 987", 0);
    converts("-91283472332", INT_MIN);
    converts("2147483648", 2147483647);
    converts("", 0);
}
