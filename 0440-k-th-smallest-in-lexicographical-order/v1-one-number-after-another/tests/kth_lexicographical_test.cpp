#include "../src/kth_lexicographical.hpp"

#include "check.hpp"

static KthLexicographical solution;

TEST(examples) {
    expectEqual(10, solution.findKthNumber(13, 2));
    expectEqual(1, solution.findKthNumber(1, 1));
    expectEqual(9, solution.findKthNumber(13, 13));
    expectEqual(999999999, solution.findKthNumber(1000000000, 1000000000));
    expectEqual(17, solution.findKthNumber(100, 10));
}
