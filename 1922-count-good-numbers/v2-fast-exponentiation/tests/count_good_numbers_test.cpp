#include "../src/count_good_numbers.hpp"

#include "check.hpp"

static CountGoodNumbers solution;

TEST(examples) {
    expectEqual(5, solution.countGoodNumbers(1));
    expectEqual(400, solution.countGoodNumbers(4));
    expectEqual(564908303, solution.countGoodNumbers(50));
    expectEqual(2000, solution.countGoodNumbers(5));
}
