#include "../src/monotonic_array.hpp"

#include "check.hpp"

static MonotonicArray solution;

TEST(examples) {
    expectTrue(solution.isMonotonic({1, 2, 2, 3}));
    expectTrue(solution.isMonotonic({6, 5, 4, 4}));
    expectFalse(solution.isMonotonic({1, 3, 2}));
    expectTrue(solution.isMonotonic({4}));
}
