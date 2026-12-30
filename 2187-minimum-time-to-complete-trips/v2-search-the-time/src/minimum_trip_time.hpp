#pragma once

#include <algorithm>
#include <climits>
#include <numeric>
#include <vector>

class MinimumTripTime {
public:
    long long minimumTime(const std::vector<int>& time, int totalTrips) {
        int fastest = INT_MAX;
        for (int t : time) fastest = std::min(fastest, t);
        long long lo = fastest, hi = static_cast<long long>(fastest) * totalTrips;
        while (lo < hi) {
            long long mid = std::midpoint(lo, hi), trips = 0;
            for (int t : time) trips += mid / t;
            if (trips >= totalTrips) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
