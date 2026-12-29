#include "../src/excel_column_title.hpp"

#include <string>

#include "check.hpp"

static ExcelColumnTitle solution;

static void titles(int n, const std::string& expected) { expectEqual(expected, solution.convertToTitle(n)); }

TEST(titlesTable) {
    titles(1, "A");
    titles(26, "Z");
    titles(27, "AA");
    titles(28, "AB");
    titles(52, "AZ");
    titles(701, "ZY");
    titles(702, "ZZ");
    titles(703, "AAA");
    titles(2147483647, "FXSHRXW");
}
