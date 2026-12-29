#pragma once

#include <iterator>
#include <string>
#include <vector>

class FirstPalindrome {
public:
    std::string firstPalindrome(const std::vector<std::string>& words) {
        for (const std::string& w : words)
            if (isPalindrome(w)) return w;
        return "";
    }

private:
    bool isPalindrome(const std::string& w) {
        for (int i = 0, j = std::ssize(w) - 1; i < j; ++i, --j)
            if (w[i] != w[j]) return false;
        return true;
    }
};
