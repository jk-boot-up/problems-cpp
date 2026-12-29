#include "../src/expression_add_operators.hpp"

#include <algorithm>
#include <climits>
#include <string>
#include <vector>

#include "check.hpp"

static ExpressionAddOperators solution;

static std::vector<std::string> sorted(const std::vector<std::string>& l) {
    std::vector<std::string> c = l;
    std::sort(c.begin(), c.end());
    return c;
}

TEST(examples) {
    expectEqual({"1*2*3", "1+2+3"}, sorted(solution.addOperators("123", 6)));
    expectEqual({"2*3+2", "2+3*2"}, sorted(solution.addOperators("232", 8)));
    expectEqual({"1*0+5", "10-5"}, sorted(solution.addOperators("105", 5)));
    expectEqual({"0*0", "0+0", "0-0"}, sorted(solution.addOperators("00", 0)));
    expectEqual({}, solution.addOperators("3456237490", 9191));
}

TEST(bigNumberWithoutOverflow) { expectEqual({"2147483647"}, solution.addOperators("2147483647", INT_MAX)); }
