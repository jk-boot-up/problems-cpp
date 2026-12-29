#include "../src/path_existence.hpp"

#include "check.hpp"

static PathExistence solution;

TEST(examples) {
    expectEqual({true, false}, solution.pathExistenceQueries(2, {1, 3}, 1, {{0, 0}, {0, 1}}));
    expectEqual({false, false, true, true},
                solution.pathExistenceQueries(4, {2, 5, 6, 8}, 2, {{0, 1}, {0, 2}, {1, 3}, {2, 3}}));
    expectEqual({true}, solution.pathExistenceQueries(3, {4, 4, 4}, 0, {{2, 0}}));
}
