#include "../src/jewels_and_stones.hpp"

#include <string>

#include "check.hpp"

static JewelsAndStones solution;

static void counts(const std::string& j, const std::string& s, int expected) {
    expectEqual(expected, solution.numJewelsInStones(j, s));
}

TEST(countsTable) {
    counts("aA", "aAAbbbb", 3);
    counts("z", "ZZ", 0);
}
