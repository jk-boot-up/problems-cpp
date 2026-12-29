#include "../src/special_array.hpp"

#include "check.hpp"

static SpecialArray solution;

TEST(examples) {
    expectEqual(2, solution.specialArray({3, 5}));
    expectEqual(-1, solution.specialArray({0, 0}));
    expectEqual(3, solution.specialArray({0, 4, 3, 0, 4}));
    expectEqual(-1, solution.specialArray({3, 6, 7, 7, 0}));
}
