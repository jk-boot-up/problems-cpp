#pragma once

#include <iterator>
#include <string>
#include <vector>

class PalindromeFromWords {
public:
    int longestPalindrome(const std::vector<std::string>& words) {
        int n = std::ssize(words), length = 0, middle = 0;
        std::vector<bool> used(n);
        for (int i = 0; i < n; ++i) {
            if (used[i]) continue;
            const std::string& w = words[i];
            for (int j = i + 1; j < n && !used[i]; ++j) {
                if (used[j] || w[0] != words[j][1] || w[1] != words[j][0]) continue;
                used[i] = used[j] = true;
                length += 4;
            }
            if (!used[i] && w[0] == w[1]) middle = 2;
        }
        return length + middle;
    }
};
