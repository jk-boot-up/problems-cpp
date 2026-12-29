#pragma once

#include <iterator>
#include <string>
#include <vector>

class ReorderedPowerOfTwo {
public:
    bool reorderedPowerOf2(int n) {
        std::string digits = std::to_string(n);
        std::vector<bool> used(digits.size());
        return build(digits, used, 0, 0);
    }

private:
    bool build(const std::string& digits, std::vector<bool>& used, int placed, long long number) {
        if (placed == std::ssize(digits)) return (number & (number - 1)) == 0;
        for (int i = 0; i < std::ssize(digits); ++i) {
            if (used[i] || (placed == 0 && digits[i] == '0')) continue;
            used[i] = true;
            if (build(digits, used, placed + 1, 10 * number + digits[i] - '0')) return true;
            used[i] = false;
        }
        return false;
    }
};
