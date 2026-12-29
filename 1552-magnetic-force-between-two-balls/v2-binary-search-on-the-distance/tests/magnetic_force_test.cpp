#include "../src/magnetic_force.hpp"

#include "check.hpp"

static MagneticForce solution;

TEST(examples) {
    expectEqual(3, solution.maxDistance({1, 2, 3, 4, 7}, 3));
    expectEqual(999999999, solution.maxDistance({5, 4, 3, 2, 1, 1000000000}, 2));
    expectEqual(1, solution.maxDistance({1, 2, 3}, 3));
    expectEqual(5, solution.maxDistance({79, 74, 57, 22}, 4));
}
