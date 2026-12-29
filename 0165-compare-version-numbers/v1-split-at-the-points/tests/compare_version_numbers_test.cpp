#include "../src/compare_version_numbers.hpp"

#include <string>

#include "check.hpp"

static CompareVersionNumbers solution;

static void compares(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.compareVersion(a, b));
}

TEST(comparesTable) {
    compares("1.2", "1.10", -1);
    compares("1.01", "1.001", 0);
    compares("1.0", "1.0.0.0", 0);
    compares("0.1", "1.1", -1);
    compares("1.0.1", "1", 1);
}
