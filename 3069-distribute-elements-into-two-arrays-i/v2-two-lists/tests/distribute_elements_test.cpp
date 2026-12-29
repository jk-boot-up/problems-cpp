#include "../src/distribute_elements.hpp"

#include "check.hpp"

static DistributeElements solution;

TEST(examples) {
    expectEqual({2, 3, 1}, solution.resultArray({2, 1, 3}));
    expectEqual({5, 3, 4, 8}, solution.resultArray({5, 4, 3, 8}));
    expectEqual({1, 2, 3, 4}, solution.resultArray({1, 2, 3, 4}));
}
