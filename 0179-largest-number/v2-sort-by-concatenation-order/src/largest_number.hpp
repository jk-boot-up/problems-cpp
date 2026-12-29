#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class LargestNumber {
public:
    std::string largestNumber(const std::vector<int>& nums) {
        std::vector<std::string> parts(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) parts[i] = std::to_string(nums[i]);
        std::stable_sort(parts.begin(), parts.end(),
                         [](const std::string& a, const std::string& b) { return (b + a) < (a + b); });
        if (parts[0] == "0") return "0";
        return join(parts, "");
    }
};
