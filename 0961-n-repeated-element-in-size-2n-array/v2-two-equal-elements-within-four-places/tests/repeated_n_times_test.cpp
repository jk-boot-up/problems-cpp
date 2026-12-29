#include "../src/repeated_n_times.hpp"

#include "check.hpp"

static RepeatedNTimes solution;

TEST(examples) {
    expectEqual(3, solution.repeatedNTimes({1, 2, 3, 3}));
    expectEqual(2, solution.repeatedNTimes({2, 1, 2, 5, 3, 2}));
    expectEqual(5, solution.repeatedNTimes({5, 1, 5, 2, 5, 3, 5, 4}));
    expectEqual(9, solution.repeatedNTimes({9, 5, 6, 9}));
}
