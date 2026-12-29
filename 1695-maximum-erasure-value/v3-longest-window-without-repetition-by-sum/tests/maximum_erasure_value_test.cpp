#include "../src/maximum_erasure_value.hpp"

#include "check.hpp"

static MaximumErasureValue solution;

TEST(examples) {
    expectEqual(17, solution.maximumUniqueSubarray({4, 2, 4, 5, 6}));
    expectEqual(8, solution.maximumUniqueSubarray({5, 2, 1, 2, 5, 2, 1, 2, 5}));
    expectEqual(7, solution.maximumUniqueSubarray({7, 7}));
}
