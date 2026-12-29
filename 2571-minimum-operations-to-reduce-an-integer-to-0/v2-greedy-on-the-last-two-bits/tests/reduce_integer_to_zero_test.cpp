#include "../src/reduce_integer_to_zero.hpp"

#include "check.hpp"

static ReduceIntegerToZero solution;

TEST(examples) {
    expectEqual(3, solution.minOperations(39));
    expectEqual(3, solution.minOperations(54));
    expectEqual(1, solution.minOperations(64));
    expectEqual(2, solution.minOperations(7));
}
