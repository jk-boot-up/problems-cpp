#include "../src/one_bit_operations.hpp"

#include "check.hpp"

static OneBitOperations solution;

TEST(examples) {
    expectEqual(2, solution.minimumOneBitOperations(3));
    expectEqual(4, solution.minimumOneBitOperations(6));
    expectEqual(0, solution.minimumOneBitOperations(0));
    expectEqual(14, solution.minimumOneBitOperations(9));
    expectEqual(1023, solution.minimumOneBitOperations(512));
}
