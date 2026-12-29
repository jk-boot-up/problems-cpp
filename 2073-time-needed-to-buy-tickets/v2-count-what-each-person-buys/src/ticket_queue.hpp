#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class TicketQueue {
public:
    int timeRequiredToBuy(const std::vector<int>& tickets, int k) {
        int time = 0;
        for (int i = 0; i < std::ssize(tickets); ++i)
            time += std::min(tickets[i], i <= k ? tickets[k] : tickets[k] - 1);
        return time;
    }
};
