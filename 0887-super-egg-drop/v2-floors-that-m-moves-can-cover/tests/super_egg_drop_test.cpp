#include "../src/super_egg_drop.hpp"

#include "check.hpp"

static SuperEggDrop solution;

TEST(examples) {
    expectEqual(2, solution.superEggDrop(1, 2));
    expectEqual(3, solution.superEggDrop(2, 6));
    expectEqual(4, solution.superEggDrop(3, 14));
    expectEqual(14, solution.superEggDrop(2, 100));
    expectEqual(14, solution.superEggDrop(100, 10000));
}
