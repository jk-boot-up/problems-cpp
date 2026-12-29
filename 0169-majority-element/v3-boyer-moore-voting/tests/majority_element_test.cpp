#include "../src/majority_element.hpp"

#include "check.hpp"

static MajorityElement solution;

TEST(example1) { expectEqual(3, solution.majorityElement({3, 2, 3})); }

TEST(example2) { expectEqual(2, solution.majorityElement({2, 2, 1, 1, 1, 2, 2})); }

TEST(single) { expectEqual(-7, solution.majorityElement({-7})); }
