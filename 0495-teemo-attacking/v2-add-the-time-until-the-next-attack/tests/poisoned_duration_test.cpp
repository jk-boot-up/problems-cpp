#include "../src/poisoned_duration.hpp"

#include "check.hpp"

static PoisonedDuration solution;

TEST(examples) {
    expectEqual(4, solution.findPoisonedDuration({1, 4}, 2));
    expectEqual(3, solution.findPoisonedDuration({1, 2}, 2));
    expectEqual(0, solution.findPoisonedDuration({1, 2}, 0));
    expectEqual(5, solution.findPoisonedDuration({3}, 5));
}
