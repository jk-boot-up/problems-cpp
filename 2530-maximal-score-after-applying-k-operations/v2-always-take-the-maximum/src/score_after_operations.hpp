#pragma once

#include <queue>
#include <vector>

class ScoreAfterOperations {
public:
    long long maxKelements(const std::vector<int>& nums, int k) {
        std::priority_queue<int> heap;
        for (int x : nums) heap.push(x);
        long long score = 0;
        while (k-- > 0) {
            int x = heap.top();
            heap.pop();
            score += x;
            heap.push((x + 2) / 3);
        }
        return score;
    }
};
