#include "../src/flight_bookings.hpp"

#include "check.hpp"

static FlightBookings solution;

TEST(examples) {
    expectEqual({10, 55, 45, 25, 25}, solution.corpFlightBookings({{1, 2, 10}, {2, 3, 20}, {2, 5, 25}}, 5));
    expectEqual({10, 25}, solution.corpFlightBookings({{1, 2, 10}, {2, 2, 15}}, 2));
    expectEqual({0, 7, 0}, solution.corpFlightBookings({{2, 2, 7}}, 3));
}
