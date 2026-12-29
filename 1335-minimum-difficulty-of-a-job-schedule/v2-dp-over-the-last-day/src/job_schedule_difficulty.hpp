#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class JobScheduleDifficulty {
public:
    int minDifficulty(const std::vector<int>& jobDifficulty, int d) {
        int n = std::ssize(jobDifficulty), none = 1'000'000;
        if (n < d) return -1;
        std::vector<int> best(n + 1, none);
        // best[j]: the first j jobs
        best[0] = 0;
        for (int day = 1; day <= d; ++day) {
            for (int j = n; j >= 0; --j) {
                int hardest = 0, b = none;
                for (int i = j; i >= day; --i) {
                    hardest = std::max(hardest, jobDifficulty[i - 1]);
                    b = std::min(b, best[i - 1] + hardest);
                }
                best[j] = b;
            }
        }
        return best[n];
    }
};
