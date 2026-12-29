#include "../src/subarrays_k_distinct.hpp"

#include "check.hpp"

static SubarraysKDistinct solution;

TEST(examples) {
    expectEqual(7, solution.subarraysWithKDistinct({1, 2, 1, 2, 3}, 2));
    expectEqual(3, solution.subarraysWithKDistinct({1, 2, 1, 3, 4}, 3));
    expectEqual(1, solution.subarraysWithKDistinct({1}, 1));
    expectEqual(6, solution.subarraysWithKDistinct({2, 2, 2}, 1));
}
