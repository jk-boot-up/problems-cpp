#pragma once

#include <queue>
#include <utility>
#include <vector>

class MinimumTripTime {
public:
    long long minimumTime(const std::vector<int>& time, int totalTrips) {
        // end, duration
        auto endsOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(endsOrder)> ends(
            endsOrder);
        for (int t : time) ends.push({t, t});
        long long now = 0;
        for (int trip = 0; trip < totalTrips; ++trip) {
            std::vector<long long> bus = ends.top();
            ends.pop();
            now = bus[0];
            bus[0] += bus[1];
            ends.push(std::move(bus));
        }
        return now;
    }
};
