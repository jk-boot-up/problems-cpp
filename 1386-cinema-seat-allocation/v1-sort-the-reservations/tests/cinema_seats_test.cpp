#include "../src/cinema_seats.hpp"

#include "check.hpp"

static CinemaSeats solution;

TEST(examples) {
    expectEqual(4, solution.maxNumberOfFamilies(3, {{1, 2}, {1, 3}, {1, 8}, {2, 6}, {3, 1}, {3, 10}}));
    expectEqual(2, solution.maxNumberOfFamilies(2, {{2, 1}, {1, 8}, {2, 6}}));
    expectEqual(4, solution.maxNumberOfFamilies(4, {{4, 3}, {1, 4}, {4, 6}, {1, 7}}));
    expectEqual(1999999999, solution.maxNumberOfFamilies(1000000000, {{5, 5}}));
}
