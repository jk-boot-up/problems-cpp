#include "../src/range_bitwise_and.hpp"

#include "check.hpp"

static RangeBitwiseAnd solution;

static void ands(int left, int right, int expected) { expectEqual(expected, solution.rangeBitwiseAnd(left, right)); }

TEST(andsTable) {
    ands(5, 7, 4);
    ands(0, 0, 0);
    ands(1, 2147483647, 0);
    ands(12, 15, 12);
    ands(6, 6, 6);
}
