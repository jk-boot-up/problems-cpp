#include "../src/excel_column_number.hpp"

#include <string>

#include "check.hpp"

static ExcelColumnNumber solution;

static void numbers(const std::string& title, int expected) { expectEqual(expected, solution.titleToNumber(title)); }

TEST(numbersTable) {
    numbers("A", 1);
    numbers("Z", 26);
    numbers("AA", 27);
    numbers("AB", 28);
    numbers("ZY", 701);
    numbers("AAA", 703);
    numbers("FXSHRXW", 2147483647);
}
