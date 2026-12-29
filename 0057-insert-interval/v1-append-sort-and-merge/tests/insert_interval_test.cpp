#include "../src/insert_interval.hpp"

#include "check.hpp"

static InsertInterval solution;

TEST(example1) { expectEqual({{1, 5}, {6, 9}}, solution.insert({{1, 3}, {6, 9}}, {2, 5})); }

TEST(mergesSeveral) {
    expectEqual({{1, 2}, {3, 10}, {12, 16}}, solution.insert({{1, 2}, {3, 5}, {6, 7}, {8, 10}, {12, 16}}, {4, 8}));
}

TEST(intoEmpty) { expectEqual({{5, 7}}, solution.insert({}, {5, 7})); }
