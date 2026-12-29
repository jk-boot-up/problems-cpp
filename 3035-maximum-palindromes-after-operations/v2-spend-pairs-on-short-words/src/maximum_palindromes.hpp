#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MaximumPalindromes {
public:
    int maxPalindromesAfterOperations(const std::vector<std::string>& words) {
        std::vector<int> count(26);
        std::vector<int> need(words.size());
        for (int i = 0; i < std::ssize(words); ++i) {
            need[i] = std::ssize(words[i]) / 2;
            for (char c : words[i]) ++count[c - 'a'];
        }
        int pairs = 0, made = 0;
        for (int c : count) pairs += c / 2;
        std::sort(need.begin(), need.end());
        for (int n : need) {
            pairs -= n;
            if (pairs < 0) break;
            ++made;
        }
        return made;
    }
};
