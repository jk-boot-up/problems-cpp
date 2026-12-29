#include "../src/cherry_pickup.hpp"

#include "check.hpp"

static CherryPickup solution;

TEST(examples) {
    expectEqual(5, solution.cherryPickup({{0, 1, -1}, {1, 0, -1}, {1, 1, 1}}));
    expectEqual(0, solution.cherryPickup({{1, 1, -1}, {1, -1, 1}, {-1, 1, 1}}));
    expectEqual(1, solution.cherryPickup({{1}}));
    expectEqual(15, solution.cherryPickup({{1, 1, 1, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 0, 0, 1},
                                           {1, 0, 0, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 0, 0, 0},
                                           {0, 0, 0, 1, 1, 1, 1}}));
}
