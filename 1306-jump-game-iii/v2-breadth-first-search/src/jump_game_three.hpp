#pragma once

#include <iterator>
#include <queue>
#include <vector>

class JumpGameThree {
public:
    bool canReach(const std::vector<int>& arr, int start) {
        std::vector<bool> seen(arr.size());
        std::queue<int> queue;
        queue.push(start);
        seen[start] = true;
        while (!queue.empty()) {
            int i = queue.front();
            queue.pop();
            if (arr[i] == 0) return true;
            for (int next : std::vector<int>{i - arr[i], i + arr[i]}) {
                if (next < 0 || next >= std::ssize(arr) || seen[next]) continue;
                seen[next] = true;
                queue.push(next);
            }
        }
        return false;
    }
};
