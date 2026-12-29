#include "../src/single_element_sorted.hpp"

#include "check.hpp"

static SingleElementSorted solution;

TEST(examples) {
    expectEqual(2, solution.singleNonDuplicate({1, 1, 2, 3, 3, 4, 4, 8, 8}));
    expectEqual(10, solution.singleNonDuplicate({3, 3, 7, 7, 10, 11, 11}));
    expectEqual(5, solution.singleNonDuplicate({5}));
    expectEqual(1, solution.singleNonDuplicate({1, 2, 2, 3, 3}));
    expectEqual(9, solution.singleNonDuplicate({2, 2, 3, 3, 9}));
}
