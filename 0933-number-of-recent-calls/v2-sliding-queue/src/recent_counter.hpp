#pragma once

#include <iterator>
#include <queue>

class RecentCounter {
    std::queue<int> pings;

public:
    int ping(int t) {
        pings.push(t);
        while (pings.front() < t - 3000) pings.pop();
        return std::ssize(pings);
    }
};
