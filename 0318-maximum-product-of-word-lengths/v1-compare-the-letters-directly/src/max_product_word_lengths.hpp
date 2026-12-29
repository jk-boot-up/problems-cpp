#pragma once

#include <iterator>
#include <string>
#include <vector>

class MaxProductWordLengths {
public:
    int maxProduct(const std::vector<std::string>& words) {
        int best = 0;
        for (int i = 0; i < std::ssize(words); ++i) {
            for (int j = i + 1; j < std::ssize(words); ++j) {
                int product = std::ssize(words[i]) * std::ssize(words[j]);
                if (product > best && !common(words[i], words[j])) best = product;
            }
        }
        return best;
    }

private:
    bool common(const std::string& a, const std::string& b) {
        for (char c : a)
            if (static_cast<int>(b.find(c)) >= 0) return true;
        return false;
    }
};
