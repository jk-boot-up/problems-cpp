#include "../src/sum_of_distances.hpp"

#include "check.hpp"

static SumOfDistances solution;

TEST(examples) {
    expectEqual({5, 0, 3, 4, 0}, solution.distance({1, 3, 1, 1, 2}));
    expectEqual({0, 0, 0}, solution.distance({0, 5, 3}));
    expectEqual({3, 2, 3}, solution.distance({4, 4, 4}));
}
