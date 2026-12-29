#include "../src/balanced_number.hpp"

#include "check.hpp"

static BalancedNumber solution;

TEST(examples) {
    expectEqual(22, solution.nextBeautifulNumber(1));
    expectEqual(1333, solution.nextBeautifulNumber(1000));
    expectEqual(3133, solution.nextBeautifulNumber(3000));
    expectEqual(1, solution.nextBeautifulNumber(0));
    expectEqual(1224444, solution.nextBeautifulNumber(1000000));
    expectEqual(122, solution.nextBeautifulNumber(22));
}
