#include "../src/integer_to_roman.hpp"

#include <string>

#include "check.hpp"

static IntegerToRoman solution;

static void converts(int num, const std::string& expected) { expectEqual(expected, solution.intToRoman(num)); }

TEST(convertsTable) {
    converts(3749, "MMMDCCXLIX");
    converts(58, "LVIII");
    converts(1994, "MCMXCIV");
    converts(4, "IV");
    converts(3999, "MMMCMXCIX");
    converts(1, "I");
}
