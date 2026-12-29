#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class FinishAllJobs {
    int best = 0;

public:
    int minimumTimeRequired(const std::vector<int>& jobs, int k) {
        std::vector<int> sorted = jobs;
        std::sort(sorted.begin(), sorted.end());
        best = INT_MAX;
        std::vector<int> time(k);
        assign(sorted, static_cast<int>(sorted.size()) - 1, time, 0);
        return best;
    }

private:
    void assign(const std::vector<int>& jobs, int i, std::vector<int>& time, int max) {
        if (max >= best) return;
        if (i < 0) {
            best = max;
            return;
        }
        for (int w = 0; w < std::ssize(time); ++w) {
            bool sameAsBefore = false;
            for (int p = 0; p < w; ++p) sameAsBefore |= time[p] == time[w];
            if (sameAsBefore) continue;
            time[w] += jobs[i];
            assign(jobs, i - 1, time, std::max(max, time[w]));
            time[w] -= jobs[i];
        }
    }
};
