#include "../src/multiplication_table.hpp"

#include "check.hpp"

static MultiplicationTable solution;

TEST(examples) {
    expectEqual(3, solution.findKthNumber(3, 3, 5));
    expectEqual(6, solution.findKthNumber(2, 3, 6));
    expectEqual(1, solution.findKthNumber(1, 1, 1));
    expectEqual(126, solution.findKthNumber(42, 34, 401));
}
