#include "../src/operations_to_zero.hpp"

#include "check.hpp"

static OperationsToZero solution;

TEST(examples) {
    expectEqual(3, solution.countOperations(2, 3));
    expectEqual(1, solution.countOperations(10, 10));
    expectEqual(0, solution.countOperations(0, 5));
    expectEqual(100000, solution.countOperations(100000, 1));
}
