#include "../src/replace_with_greatest_on_right.hpp"

#include "check.hpp"

static ReplaceWithGreatestOnRight solution;

TEST(examples) {
    expectEqual({18, 6, 6, 6, 1, -1}, solution.replaceElements({17, 18, 5, 4, 6, 1}));
    expectEqual({-1}, solution.replaceElements({400}));
}
