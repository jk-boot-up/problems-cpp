#include "../src/two_city_scheduling.hpp"

#include "check.hpp"

static TwoCityScheduling solution;

TEST(examples) {
    expectEqual(110, solution.twoCitySchedCost({{10, 20}, {30, 200}, {400, 50}, {30, 20}}));
    expectEqual(1859,
                solution.twoCitySchedCost({{259, 770}, {448, 54}, {926, 667}, {184, 139}, {840, 118}, {577, 469}}));
    expectEqual(3086,
                solution.twoCitySchedCost(
                    {{515, 563}, {451, 713}, {537, 709}, {343, 819}, {855, 779}, {457, 60}, {650, 359}, {631, 42}}));
}
