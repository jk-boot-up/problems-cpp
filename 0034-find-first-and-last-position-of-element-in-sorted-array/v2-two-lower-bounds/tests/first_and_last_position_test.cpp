#include "../src/first_and_last_position.hpp"

#include "check.hpp"

static FirstAndLastPosition solution;

TEST(present) { expectEqual({3, 4}, solution.searchRange({5, 7, 7, 8, 8, 10}, 8)); }

TEST(absent) {
    expectEqual({-1, -1}, solution.searchRange({5, 7, 7, 8, 8, 10}, 6));
    expectEqual({-1, -1}, solution.searchRange({}, 0));
}

TEST(maxValue) { expectEqual({0, 1}, solution.searchRange({2147483647, 2147483647}, 2147483647)); }
