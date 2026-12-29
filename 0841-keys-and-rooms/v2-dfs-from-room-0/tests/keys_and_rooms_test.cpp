#include "../src/keys_and_rooms.hpp"

#include "check.hpp"

static KeysAndRooms solution;

TEST(examples) {
    expectTrue(solution.canVisitAllRooms({{1}, {2}, {3}, {}}));
    expectFalse(solution.canVisitAllRooms({{1, 3}, {3, 0, 1}, {2}, {0}}));
}
