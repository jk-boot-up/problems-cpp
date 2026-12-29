#include "../src/roman_to_integer.hpp"

#include <string>

#include "check.hpp"

static RomanToInteger solution;

static void converts(const std::string& roman, int expected) { expectEqual(expected, solution.romanToInt(roman)); }

TEST(convertsTable) {
    converts("III", 3);
    converts("LVIII", 58);
    converts("MCMXCIV", 1994);
    converts("IV", 4);
    converts("MMMCMXCIX", 3999);
}
