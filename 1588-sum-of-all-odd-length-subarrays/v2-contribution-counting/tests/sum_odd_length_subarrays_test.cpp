#include "../src/sum_odd_length_subarrays.hpp"

#include "check.hpp"

static SumOddLengthSubarrays solution;

TEST(examples) {
    expectEqual(58, solution.sumOddLengthSubarrays({1, 4, 2, 5, 3}));
    expectEqual(3, solution.sumOddLengthSubarrays({1, 2}));
    expectEqual(66, solution.sumOddLengthSubarrays({10, 11, 12}));
    expectEqual(7, solution.sumOddLengthSubarrays({7}));
}
