#include "../src/hamster_food_buckets.hpp"

#include "check.hpp"

static HamsterFoodBuckets solution;

TEST(examples) {
    expectEqual(2, solution.minimumBuckets("H..H"));
    expectEqual(1, solution.minimumBuckets(".H.H."));
    expectEqual(-1, solution.minimumBuckets(".HHH."));
    expectEqual(-1, solution.minimumBuckets("H"));
    expectEqual(0, solution.minimumBuckets("..."));
    expectEqual(3, solution.minimumBuckets(".HH.H.H.H.."));
}
