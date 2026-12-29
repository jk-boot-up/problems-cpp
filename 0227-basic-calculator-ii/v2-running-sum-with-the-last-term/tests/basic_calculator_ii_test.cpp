#include "../src/basic_calculator_ii.hpp"

#include <string>

#include "check.hpp"

static BasicCalculatorII solution;

static void evaluates(const std::string& s, int expected) { expectEqual(expected, solution.calculate(s)); }

TEST(evaluatesTable) {
    evaluates("3+2*2", 7);
    evaluates("3/2", 1);
    evaluates("3+5 / 2", 5);
    evaluates("14-3/2", 13);
    evaluates("1-1+1", 1);
    evaluates("0", 0);
    evaluates("2*3*4-10/3", 21);
    evaluates("1-5/2", -1);
    evaluates("42", 42);
}
