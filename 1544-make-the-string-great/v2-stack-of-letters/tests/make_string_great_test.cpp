#include "../src/make_string_great.hpp"

#include "check.hpp"

static MakeStringGreat solution;

TEST(examples) {
    expectEqual("leetcode", solution.makeGood("leEeetcode"));
    expectEqual("", solution.makeGood("abBAcC"));
    expectEqual("s", solution.makeGood("s"));
    expectEqual("aa", solution.makeGood("aa"));
    expectEqual("", solution.makeGood("PpXxPxXp"));
}
