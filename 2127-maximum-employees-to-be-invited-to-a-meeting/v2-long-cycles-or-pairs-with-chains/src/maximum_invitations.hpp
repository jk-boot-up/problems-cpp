#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class MaximumInvitations {
public:
    int maximumInvitations(const std::vector<int>& favorite) {
        int n = std::ssize(favorite);
        std::vector<int> fans(n);
        std::vector<int> chain(n);
        for (int f : favorite) ++fans[f];
        std::queue<int> queue;
        for (int i = 0; i < n; ++i)
            if (fans[i] == 0) queue.push(i);
        while (!queue.empty()) {
            int i = queue.front();
            queue.pop();
            int f = favorite[i];
            fans[i] = -1;  // not on a cycle
            chain[f] = std::max(chain[f], chain[i] + 1);
            if (--fans[f] == 0) queue.push(f);
        }
        int longest = 0, pairs = 0;
        for (int i = 0; i < n; ++i) {
            int length = 0;
            for (int j = i; fans[j] > 0; j = favorite[j]) {
                fans[j] = -1;
                ++length;
            }
            if (length == 2) pairs += 2 + chain[i] + chain[favorite[i]];
            else longest = std::max(longest, length);
        }
        return std::max(longest, pairs);
    }
};
