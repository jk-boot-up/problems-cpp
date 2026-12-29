#pragma once

#include <iterator>
#include <string>
#include <vector>

class LargestNumber {
public:
    std::string largestNumber(const std::vector<int>& nums) {
        std::vector<std::string> rest;
        for (int x : nums) rest.push_back(std::to_string(x));
        std::string out;
        while (!rest.empty()) {
            int best = 0;
            for (int i = 1; i < std::ssize(rest); ++i)
                if (rest[i] + rest[best] > rest[best] + rest[i]) best = i;
            out += rest[best];
            rest.erase(rest.begin() + best);
        }
        return out[0] == '0' ? "0" : out;
    }
};
