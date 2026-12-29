#include "../src/randomized_collection.hpp"

#include "check.hpp"

TEST(examples) {
    RandomizedCollection c;
    expectTrue(c.insert(1));
    expectFalse(c.insert(1));
    expectTrue(c.insert(2));
    int ones = 0;
    for (int i = 0; i < 3000; ++i)
        if (c.getRandom() == 1) ++ones;
    expectTrue(ones > 1700 && ones < 2300);
    expectTrue(c.remove(1));
    expectTrue(c.remove(1));
    expectFalse(c.remove(1));
    expectEqual(2, c.getRandom());
    expectTrue(c.insert(1));
    expectTrue(c.remove(2));
    expectEqual(1, c.getRandom());
}
