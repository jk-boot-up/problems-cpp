#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class JobScheduleDifficulty {
public:
    int minDifficulty(const std::vector<int>& jobDifficulty, int d) {
        return std::ssize(jobDifficulty) < d ? -1 : best(jobDifficulty, 0, d);
    }

private:
    int best(const std::vector<int>& jobs, int i, int d) {
        int hardest = 0, best = INT_MAX;
        for (int j = i; j <= std::ssize(jobs) - d; ++j) {
            hardest = std::max(hardest, jobs[j]);
            if (d > 1) best = std::min(best, hardest + this->best(jobs, j + 1, d - 1));
        }
        return d == 1 ? hardest : best;
    }
};
