#include "../src/count_and_say.hpp"

#include <string>

#include "check.hpp"

static CountAndSay solution;

static void terms(int n, const std::string& expected) { expectEqual(expected, solution.countAndSay(n)); }

TEST(termsTable) {
    terms(1, "1");
    terms(2, "11");
    terms(3, "21");
    terms(4, "1211");
    terms(5, "111221");
    terms(6, "312211");
}
