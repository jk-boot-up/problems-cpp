#include "../src/substring_beauty.hpp"

#include "check.hpp"

static SubstringBeauty solution;

TEST(examples) {
    expectEqual(5, solution.beautySum("aabcb"));
    expectEqual(17, solution.beautySum("aabcbaa"));
    expectEqual(0, solution.beautySum("abc"));
}
