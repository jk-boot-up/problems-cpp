#pragma once

#include <string>
#include <vector>

class PalindromeFromWords {
public:
    int longestPalindrome(const std::vector<std::string>& words) {
        std::vector<std::vector<int>> waiting(26, std::vector<int>(26));
        int length = 0, twins = 0;
        for (const std::string& w : words) {
            int a = w[0] - 'a', b = w[1] - 'a';
            if (waiting[b][a] > 0) {
                --waiting[b][a];
                length += 4;
                if (a == b) --twins;
            } else {
                ++waiting[a][b];
                if (a == b) ++twins;
            }
        }
        return length + (twins > 0 ? 2 : 0);
    }
};
