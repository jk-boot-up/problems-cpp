#pragma once

#include <iterator>
#include <string>
#include <vector>

class EvenNumberOfDigits {
public:
    int findNumbers(const std::vector<int>& nums) {
        int count = 0;
        for (int x : nums)
            if (std::ssize(std::to_string(x)) % 2 == 0) ++count;
        return count;
    }
};
