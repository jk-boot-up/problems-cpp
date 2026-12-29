#include "../src/shortest_identical_run.hpp"

#include "check.hpp"

static ShortestIdenticalRun solution;

TEST(examples) {
    expectEqual(2, solution.minLength("000001", 1));
    expectEqual(1, solution.minLength("0000", 2));
    expectEqual(1, solution.minLength("0101", 0));
    expectEqual(2, solution.minLength("0011", 1));
    expectEqual(3, solution.minLength("0000000111", 1));
    expectEqual(7, solution.minLength("0000000", 0));
}
