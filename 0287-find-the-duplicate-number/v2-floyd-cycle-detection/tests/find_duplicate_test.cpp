#include "../src/find_duplicate.hpp"

#include "check.hpp"

static FindDuplicate solution;

TEST(examples) {
    expectEqual(2, solution.findDuplicate({1, 3, 4, 2, 2}));
    expectEqual(3, solution.findDuplicate({3, 1, 3, 4, 2}));
    expectEqual(3, solution.findDuplicate({3, 3, 3, 3, 3}));
}
