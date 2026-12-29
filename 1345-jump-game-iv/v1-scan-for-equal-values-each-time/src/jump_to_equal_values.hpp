#pragma once

#include <cstdlib>
#include <iterator>
#include <queue>
#include <vector>

class JumpToEqualValues {
public:
    int minJumps(const std::vector<int>& arr) {
        int n = std::ssize(arr);
        std::vector<int> steps(n, -1);
        steps[0] = 0;
        std::queue<int> queue;
        queue.push(0);
        while (steps[n - 1] < 0) {
            int i = queue.front();
            queue.pop();
            for (int j = 0; j < n; ++j) {
                if (steps[j] >= 0 || (arr[j] != arr[i] && std::abs(i - j) != 1)) continue;
                steps[j] = steps[i] + 1;
                queue.push(j);
            }
        }
        return steps[n - 1];
    }
};
