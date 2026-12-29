#include "../src/days_for_bouquets.hpp"

#include "check.hpp"

static DaysForBouquets solution;

TEST(examples) {
    expectEqual(3, solution.minDays({1, 10, 3, 10, 2}, 3, 1));
    expectEqual(-1, solution.minDays({1, 10, 3, 10, 2}, 3, 2));
    expectEqual(12, solution.minDays({7, 7, 7, 7, 12, 7, 7}, 2, 3));
    expectEqual(1000000000, solution.minDays({1000000000, 1000000000}, 1, 1));
}
