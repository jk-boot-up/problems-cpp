#include "../src/randomized_set.hpp"

#include <random>
#include <set>

#include "check.hpp"

TEST(exampleSequence) {
    RandomizedSet set;
    expectTrue(set.insert(1));
    expectFalse(set.remove(2));
    expectTrue(set.insert(2));
    int any = set.getRandom();
    expectTrue(any == 1 || any == 2);
    expectTrue(set.remove(1));
    expectFalse(set.insert(2));
    expectEqual(2, set.getRandom());
}

TEST(removeMiddleKeepsOthers) {
    RandomizedSet set(std::mt19937(1));
    for (int i = 0; i < 5; ++i) set.insert(i);
    expectTrue(set.remove(2));
    std::set<int> seen;
    for (int i = 0; i < 200; ++i) seen.insert(set.getRandom());
    expectEqual({0, 1, 3, 4}, seen);
}
