#include "../src/add_strings.hpp"

#include <string>

#include "check.hpp"

static AddStrings solution;

static void sums(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.addStrings(a, b));
}

TEST(sumsTable) {
    sums("11", "123", "134");
    sums("456", "77", "533");
    sums("0", "0", "0");
    sums("999", "1", "1000");
    sums("1", "9999", "10000");
    sums("123456789123456789", "987654321987654321", "1111111111111111110");
}
