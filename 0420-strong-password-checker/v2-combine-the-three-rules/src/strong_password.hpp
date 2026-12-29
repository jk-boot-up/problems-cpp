#pragma once

#include <algorithm>
#include <cctype>
#include <iterator>
#include <string>
#include <vector>

class StrongPassword {
public:
    int strongPasswordChecker(const std::string& password) {
        int n = std::ssize(password), lower = 1, upper = 1, digit = 1, replacements = 0;
        std::vector<int> runs(3);  // number of long runs by length % 3
        for (int i = 0, j; i < n; i = j) {
            char c = password[i];
            if (std::islower(c)) lower = 0;
            else if (std::isupper(c)) upper = 0;
            else if (std::isdigit(c)) digit = 0;
            for (j = i; j < n && password[j] == c;) ++j;
            if (j - i < 3) continue;
            replacements += (j - i) / 3;
            ++runs[(j - i) % 3];
        }
        int missing = lower + upper + digit;
        if (n < 6) return std::max(6 - n, missing);
        if (n <= 20) return std::max(replacements, missing);
        int delete_ = n - 20, left = delete_;
        for (int cost = 1; cost <= 2; ++cost) {
            int saved = std::min(runs[cost - 1], left / cost);
            replacements -= saved;
            left -= saved * cost;
        }
        replacements = std::max(0, replacements - left / 3);
        return delete_ + std::max(replacements, missing);
    }
};
