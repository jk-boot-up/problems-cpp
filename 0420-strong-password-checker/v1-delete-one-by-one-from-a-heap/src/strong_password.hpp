#pragma once

#include <algorithm>
#include <bit>
#include <cctype>
#include <iterator>
#include <queue>
#include <string>
#include <vector>

class StrongPassword {
public:
    int strongPasswordChecker(const std::string& password) {
        int n = std::ssize(password), kinds = 0, replacements = 0;
        // the run whose length mod 3 is smallest comes first
        auto later = [](int a, int b) { return a % 3 != b % 3 ? a % 3 > b % 3 : a > b; };
        std::priority_queue<int, std::vector<int>, decltype(later)> runs(later);
        for (int i = 0, j; i < n; i = j) {
            char c = password[i];
            kinds |= std::islower(c) ? 1 : std::isupper(c) ? 2 : std::isdigit(c) ? 4 : 0;
            for (j = i; j < n && password[j] == c;) ++j;
            if (j - i >= 3) runs.push(j - i);
        }
        int missing = 3 - std::popcount(static_cast<unsigned>(kinds));
        if (n < 6) return std::max(6 - n, missing);
        int remove = std::max(0, n - 20);
        for (int k = 0; k < remove && !runs.empty(); ++k) {
            int length = runs.top() - 1;
            runs.pop();
            if (length >= 3) runs.push(length);
        }
        for (; !runs.empty(); runs.pop()) replacements += runs.top() / 3;
        return remove + std::max(replacements, missing);
    }
};
