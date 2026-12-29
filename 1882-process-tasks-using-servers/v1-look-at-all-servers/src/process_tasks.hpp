#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class ProcessTasks {
public:
    std::vector<int> assignTasks(const std::vector<int>& servers, const std::vector<int>& tasks) {
        int n = std::ssize(servers);
        std::vector<long long> freeAt(n);
        std::vector<int> answer(tasks.size());
        long long time = 0;
        for (int j = 0; j < std::ssize(tasks); ++j) {
            long long earliest = LLONG_MAX;
            for (long long f : freeAt) earliest = std::min(earliest, f);
            time = std::max(std::max<long long>(time, j), earliest);
            int best = -1;
            for (int i = 0; i < n; ++i)
                if (freeAt[i] <= time && (best < 0 || servers[i] < servers[best])) best = i;
            answer[j] = best;
            freeAt[best] = time + tasks[j];
        }
        return answer;
    }
};
