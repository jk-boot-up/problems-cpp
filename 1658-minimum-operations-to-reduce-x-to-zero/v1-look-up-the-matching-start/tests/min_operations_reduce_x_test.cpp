#include "../src/min_operations_reduce_x.hpp"

#include "check.hpp"

static MinOperationsReduceX solution;

TEST(examples) {
    expectEqual(2, solution.minOperations({1, 1, 4, 2, 3}, 5));
    expectEqual(-1, solution.minOperations({5, 6, 7, 8, 9}, 4));
    expectEqual(5, solution.minOperations({3, 2, 20, 1, 1, 3}, 10));
    expectEqual(-1, solution.minOperations({1, 1}, 3));
    expectEqual(1, solution.minOperations({5}, 5));
    expectEqual(3, solution.minOperations({1, 2, 3}, 6));
}
