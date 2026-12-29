#include "../src/grumpy_bookstore_owner.hpp"

#include "check.hpp"

static GrumpyBookstoreOwner solution;

TEST(examples) {
    expectEqual(16, solution.maxSatisfied({1, 0, 1, 2, 1, 1, 7, 5}, {0, 1, 0, 1, 0, 1, 0, 1}, 3));
    expectEqual(1, solution.maxSatisfied({1}, {0}, 1));
    expectEqual(9, solution.maxSatisfied({4, 5}, {1, 1}, 2));
    expectEqual(5, solution.maxSatisfied({4, 5}, {1, 1}, 1));
}
