#pragma once

#include <vector>

#include "my_hash_map.hpp"

class TargetSum {
public:
    int findTargetSumWays(const std::vector<int>& nums, int target) {
        MyHashMap<int, int> ways;
        ways[0] = 1;
        for (int x : nums) {
            MyHashMap<int, int> next;
            for (int sum : ways.keys()) {
                next[sum + x] += ways.at(sum);
                next[sum - x] += ways.at(sum);
            }
            ways = next;
        }
        return ways.getOrDefault(target, 0);
    }
};
