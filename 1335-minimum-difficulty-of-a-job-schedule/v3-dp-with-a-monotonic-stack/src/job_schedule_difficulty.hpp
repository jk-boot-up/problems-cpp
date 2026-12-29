#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class JobScheduleDifficulty {
public:
    int minDifficulty(const std::vector<int>& jobDifficulty, int d) {
        int n = std::ssize(jobDifficulty);
        if (n < d) return -1;
        std::vector<int> best(n);
        std::vector<int> stack(n);
        std::fill(best.begin(), best.end(), 1'000'000);
        for (int day = 0; day < d; ++day) {
            std::vector<int> next(n);
            int top = -1;
            for (int j = day; j < n; ++j) {
                next[j] = (j == 0 ? 0 : best[j - 1]) + jobDifficulty[j];
                if (day > 0 && j == 0) next[j] = 1'000'000;
                while (top >= 0 && jobDifficulty[stack[top]] <= jobDifficulty[j]) {
                    int i = stack[top--];
                    next[j] = std::min(next[j], next[i] - jobDifficulty[i] + jobDifficulty[j]);
                }
                if (top >= 0) next[j] = std::min(next[j], next[stack[top]]);
                stack[++top] = j;
            }
            best = next;
            for (int j = 0; j < day; ++j) best[j] = 1'000'000;
            if (day == 0)
                for (int j = 1; j < n; ++j) best[j] = std::max(best[j - 1], jobDifficulty[j]);
        }
        return best[n - 1];
    }
};
