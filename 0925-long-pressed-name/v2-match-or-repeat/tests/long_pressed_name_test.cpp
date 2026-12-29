#include "../src/long_pressed_name.hpp"

#include "check.hpp"

static LongPressedName solution;

TEST(examples) {
    expectTrue(solution.isLongPressedName("alex", "aaleex"));
    expectFalse(solution.isLongPressedName("saeed", "ssaaedd"));
    expectTrue(solution.isLongPressedName("aab", "aaabb"));
    expectFalse(solution.isLongPressedName("alex", "aaleexa"));
    expectFalse(solution.isLongPressedName("alexd", "ale"));
}
