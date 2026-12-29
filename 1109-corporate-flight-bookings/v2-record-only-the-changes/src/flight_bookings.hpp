#pragma once

#include <vector>

class FlightBookings {
public:
    std::vector<int> corpFlightBookings(const std::vector<std::vector<int>>& bookings, int n) {
        std::vector<int> seats(n);
        for (const std::vector<int>& b : bookings) {
            seats[b[0] - 1] += b[2];
            if (b[1] < n) seats[b[1]] -= b[2];
        }
        for (int i = 1; i < n; ++i) seats[i] += seats[i - 1];
        return seats;
    }
};
