#include "../src/add_binary.hpp"

#include <string>

#include "check.hpp"

static AddBinary solution;

static void adds(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.addBinary(a, b));
}

TEST(addsTable) {
    adds("11", "1", "100");
    adds("1010", "1011", "10101");
    adds("0", "0", "0");
    adds("1111", "1111", "11110");
}
