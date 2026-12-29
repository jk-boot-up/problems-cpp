#include "../src/asteroid_collision.hpp"

#include "check.hpp"

static AsteroidCollision solution;

TEST(examples) {
    expectEqual({5, 10}, solution.asteroidCollision({5, 10, -5}));
    expectEqual({}, solution.asteroidCollision({8, -8}));
    expectEqual({10}, solution.asteroidCollision({10, 2, -5}));
    expectEqual({-2, -1, 1, 2}, solution.asteroidCollision({-2, -1, 1, 2}));
}
