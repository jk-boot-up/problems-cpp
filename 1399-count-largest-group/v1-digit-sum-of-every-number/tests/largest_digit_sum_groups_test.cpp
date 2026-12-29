#include "../src/largest_digit_sum_groups.hpp"

#include "check.hpp"

static LargestDigitSumGroups solution;

TEST(examples) {
    expectEqual(4, solution.countLargestGroup(13));
    expectEqual(2, solution.countLargestGroup(2));
    expectEqual(6, solution.countLargestGroup(15));
    expectEqual(5, solution.countLargestGroup(24));
    expectEqual(1, solution.countLargestGroup(10000));
}
