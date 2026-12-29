#include "../src/minimum_length_after_removal.hpp"

#include "check.hpp"

static MinimumLengthAfterRemoval solution;

TEST(examples) {
    expectEqual(2, solution.minLength("ABFCACDB"));
    expectEqual(5, solution.minLength("ACBBD"));
    expectEqual(0, solution.minLength("ACDB"));
}
