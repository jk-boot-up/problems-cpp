#include "../src/basic_calculator.hpp"

#include <string>

#include "check.hpp"

static BasicCalculator solution;

static void evaluates(const std::string& s, int expected) { expectEqual(expected, solution.calculate(s)); }

TEST(evaluatesTable) {
    evaluates("1 + 1", 2);
    evaluates(" 2-1 + 2 ", 3);
    evaluates("(1+(4+5+2)-3)+(6+8)", 23);
    evaluates("-(2 + 3)", -5);
    evaluates("1-(     -2)", 3);
    evaluates("2147483647", 2147483647);
}
