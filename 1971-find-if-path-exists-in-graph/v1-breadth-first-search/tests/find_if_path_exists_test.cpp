#include "../src/find_if_path_exists.hpp"

#include "check.hpp"

static FindIfPathExists solution;

TEST(examples) {
    expectTrue(solution.validPath(3, {{0, 1}, {1, 2}, {2, 0}}, 0, 2));
    expectFalse(solution.validPath(6, {{0, 1}, {0, 2}, {3, 5}, {5, 4}, {4, 3}}, 0, 5));
    expectTrue(solution.validPath(1, {}, 0, 0));
    expectTrue(solution.validPath(5, {{0, 4}, {4, 3}, {3, 1}}, 0, 1));
}
