#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MostProfitAssignment {
public:
    int maxProfitAssignment(const std::vector<int>& difficulty, const std::vector<int>& profit,
                            const std::vector<int>& worker) {
        int n = std::ssize(profit), total = 0, best = 0, next = 0;
        std::vector<std::vector<int>> jobs(n);
        for (int i = 0; i < n; ++i) jobs[i] = {difficulty[i], profit[i]};
        std::stable_sort(jobs.begin(), jobs.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<int> abilities = worker;
        std::sort(abilities.begin(), abilities.end());
        for (int w : abilities) {
            while (next < n && jobs[next][0] <= w) best = std::max(best, jobs[next++][1]);
            total += best;
        }
        return total;
    }
};
