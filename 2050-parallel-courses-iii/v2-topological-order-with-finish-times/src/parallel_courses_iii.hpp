#pragma once

#include <algorithm>
#include <queue>
#include <vector>

class ParallelCoursesIII {
public:
    int minimumTime(int n, const std::vector<std::vector<int>>& relations, const std::vector<int>& time) {
        std::vector<std::vector<int>> next(n);
        std::vector<int> waiting(n);
        std::vector<int> start(n);
        for (const std::vector<int>& r : relations) {
            next[r[0] - 1].push_back(r[1] - 1);
            ++waiting[r[1] - 1];
        }
        std::queue<int> ready;
        for (int i = 0; i < n; ++i)
            if (waiting[i] == 0) ready.push(i);
        int months = 0;
        while (!ready.empty()) {
            int c = ready.front();
            ready.pop();
            int end = start[c] + time[c];
            months = std::max(months, end);
            for (int d : next[c]) {
                start[d] = std::max(start[d], end);
                if (--waiting[d] == 0) ready.push(d);
            }
        }
        return months;
    }
};
