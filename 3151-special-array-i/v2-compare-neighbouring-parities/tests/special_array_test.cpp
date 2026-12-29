#include "../src/special_array.hpp"

#include "check.hpp"

static SpecialArray solution;

TEST(examples) {
    expectTrue(solution.isArraySpecial({1}));
    expectTrue(solution.isArraySpecial({2, 1, 4}));
    expectFalse(solution.isArraySpecial({4, 3, 1, 6}));
}
