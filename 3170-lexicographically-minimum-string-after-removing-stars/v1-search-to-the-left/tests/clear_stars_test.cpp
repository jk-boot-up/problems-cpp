#include "../src/clear_stars.hpp"

#include "check.hpp"

static ClearStars solution;

TEST(examples) {
    expectEqual("aab", solution.clearStars("aaba*"));
    expectEqual("abc", solution.clearStars("abc"));
    expectEqual("", solution.clearStars("de**"));
    expectEqual("bcd", solution.clearStars("bacda**"));
}
