#include "../src/boats_to_save_people.hpp"

#include "check.hpp"

static BoatsToSavePeople solution;

TEST(examples) {
    expectEqual(1, solution.numRescueBoats({1, 2}, 3));
    expectEqual(3, solution.numRescueBoats({3, 2, 2, 1}, 3));
    expectEqual(4, solution.numRescueBoats({3, 5, 3, 4}, 5));
}
