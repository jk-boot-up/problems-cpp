#pragma once

#include <iterator>
#include <queue>
#include <vector>

class TicketQueue {
public:
    int timeRequiredToBuy(const std::vector<int>& tickets, int k) {
        std::vector<int> left = tickets;
        std::queue<int> queue;
        for (int i = 0; i < std::ssize(left); ++i) queue.push(i);
        for (int time = 1;; ++time) {
            int i = queue.front();
            queue.pop();
            if (--left[i] > 0) queue.push(i);
            else if (i == k) return time;
        }
    }
};
