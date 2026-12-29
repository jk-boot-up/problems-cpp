#include "../src/almost_missing.hpp"

#include "check.hpp"

static AlmostMissing solution;

TEST(examples) {
    expectEqual(7, solution.largestInteger({3, 9, 2, 1, 7}, 3));
    expectEqual(3, solution.largestInteger({3, 9, 7, 2, 1, 7}, 4));
    expectEqual(-1, solution.largestInteger({0, 0}, 1));
    expectEqual(4, solution.largestInteger({4, 4}, 2));
}
