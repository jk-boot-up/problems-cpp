#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class PalindromeInsertions {
public:
    int minInsertions(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> steps(n);
        for (int i = n - 1; i >= 0; --i) {
            int diagonal = 0;  // steps(i + 1, j - 1)
            for (int j = i + 1; j < n; ++j) {
                int old = steps[j];
                steps[j] = s[i] == s[j] ? diagonal : 1 + std::min(old, steps[j - 1]);
                diagonal = old;
            }
        }
        return steps[n - 1];
    }
};
