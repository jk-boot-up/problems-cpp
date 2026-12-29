#include "../src/maximum_balloons.hpp"

#include <string>

#include "check.hpp"

static MaximumBalloons solution;

static void counts(const std::string& text, int expected) { expectEqual(expected, solution.maxNumberOfBalloons(text)); }

TEST(countsTable) {
    counts("nlaebolko", 1);
    counts("loonbalxballpoon", 2);
    counts("leetcode", 0);
}
