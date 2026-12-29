#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "my_hash_map.hpp"

class JumpToEqualValues {
public:
    int minJumps(const std::vector<int>& arr) {
        int n = std::ssize(arr);
        MyHashMap<int, std::vector<int>> places;
        for (int i = 0; i < n; ++i) places[arr[i]].push_back(i);
        std::vector<bool> seen(n);
        seen[0] = true;
        std::queue<int> queue;
        queue.push(0);
        for (int steps = 0;; ++steps) {
            for (int left = std::ssize(queue); left > 0; --left) {
                int i = queue.front();
                queue.pop();
                if (i == n - 1) return steps;
                std::vector<int> next = places.getOrDefault(arr[i], {});
                places.erase(arr[i]);
                next.push_back(i + 1);
                if (i > 0) next.push_back(i - 1);
                for (int j : next) {
                    if (seen[j]) continue;
                    seen[j] = true;
                    queue.push(j);
                }
            }
        }
    }
};
