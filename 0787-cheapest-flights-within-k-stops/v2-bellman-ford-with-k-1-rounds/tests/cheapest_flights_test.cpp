#include "../src/cheapest_flights.hpp"

#include "check.hpp"

static CheapestFlights solution;

TEST(examples) {
    expectEqual(
        700, solution.findCheapestPrice(4, {{0, 1, 100}, {1, 2, 100}, {2, 0, 100}, {1, 3, 600}, {2, 3, 200}}, 0, 3, 1));
    expectEqual(200, solution.findCheapestPrice(3, {{0, 1, 100}, {1, 2, 100}, {0, 2, 500}}, 0, 2, 1));
    expectEqual(500, solution.findCheapestPrice(3, {{0, 1, 100}, {1, 2, 100}, {0, 2, 500}}, 0, 2, 0));
}
