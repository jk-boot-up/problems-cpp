#pragma once

#include <iterator>
#include <stack>
#include <vector>

#include "my_hash_map.hpp"

class NextGreaterElementI {
public:
    std::vector<int> nextGreaterElement(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        MyHashMap<int, int> next;
        std::stack<int> stack;
        for (int x : nums2) {
            while (!stack.empty() && stack.top() < x) {
                next[stack.top()] = x;
                stack.pop();
            }
            stack.push(x);
        }
        std::vector<int> out(nums1.size());
        for (int i = 0; i < std::ssize(nums1); ++i) out[i] = next.getOrDefault(nums1[i], -1);
        return out;
    }
};
