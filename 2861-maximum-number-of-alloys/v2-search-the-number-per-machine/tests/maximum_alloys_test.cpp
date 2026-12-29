#include "../src/maximum_alloys.hpp"

#include "check.hpp"

static MaximumAlloys solution;

TEST(examples) {
    expectEqual(2, solution.maxNumberOfAlloys(3, 2, 15, {{1, 1, 1}, {1, 1, 10}}, {0, 0, 0}, {1, 2, 3}));
    expectEqual(5, solution.maxNumberOfAlloys(3, 2, 15, {{1, 1, 1}, {1, 1, 10}}, {0, 0, 100}, {1, 2, 3}));
    expectEqual(2, solution.maxNumberOfAlloys(2, 3, 10, {{2, 1}, {1, 2}, {1, 1}}, {1, 1}, {5, 5}));
    expectEqual(0, solution.maxNumberOfAlloys(1, 1, 0, {{1}}, {0}, {1}));
}
