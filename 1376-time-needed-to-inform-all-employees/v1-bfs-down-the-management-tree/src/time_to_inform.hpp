#pragma once

#include <algorithm>
#include <queue>
#include <vector>

class TimeToInform {
public:
    int numOfMinutes(int n, int headID, const std::vector<int>& manager, const std::vector<int>& informTime) {
        std::vector<int> firstChild(n);
        std::vector<int> nextSibling(n);
        std::vector<int> time(n);
        std::fill(firstChild.begin(), firstChild.end(), -1);
        for (int i = 0; i < n; ++i)
            if (manager[i] != -1) {
                nextSibling[i] = firstChild[manager[i]];
                firstChild[manager[i]] = i;
            }
        std::queue<int> queue;
        queue.push(headID);
        int best = 0;
        while (!queue.empty()) {
            int p = queue.front();
            queue.pop();
            best = std::max(best, time[p]);
            for (int c = firstChild[p]; c != -1; c = nextSibling[c]) {
                time[c] = time[p] + informTime[p];
                queue.push(c);
            }
        }
        return best;
    }
};
