#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MaximumPalindromes {
public:
    int maxPalindromesAfterOperations(const std::vector<std::string>& words) {
        std::vector<int> count(26);
        for (const std::string& w : words)
            for (char c : w) ++count[c - 'a'];
        int pairs = 0;
        for (int c : count) pairs += c / 2;
        std::vector<int> most(pairs + 1);
        for (const std::string& w : words)
            for (int p = pairs; p >= std::ssize(w) / 2; --p)
                most[p] = std::max(most[p], most[p - std::ssize(w) / 2] + 1);
        return most[pairs];
    }
};
