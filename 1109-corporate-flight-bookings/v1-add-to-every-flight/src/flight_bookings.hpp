#pragma once

#include <vector>

class FlightBookings {
public:
    std::vector<int> corpFlightBookings(const std::vector<std::vector<int>>& bookings, int n) {
        std::vector<int> seats(n);
        for (const std::vector<int>& b : bookings)
            for (int f = b[0] - 1; f < b[1]; ++f) seats[f] += b[2];
        return seats;
    }
};
