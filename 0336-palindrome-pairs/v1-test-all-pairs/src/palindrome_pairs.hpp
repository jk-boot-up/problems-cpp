#pragma once

#include <iterator>
#include <string>
#include <vector>

class PalindromePairs {
public:
    std::vector<std::vector<int>> palindromePairs(const std::vector<std::string>& words) {
        std::vector<std::vector<int>> out;
        for (int i = 0; i < std::ssize(words); ++i)
            for (int j = 0; j < std::ssize(words); ++j)
                if (i != j && palindrome(words[i], words[j])) out.push_back({i, j});
        return out;
    }

private:
    bool palindrome(const std::string& a, const std::string& b) {
        int n = std::ssize(a) + std::ssize(b);
        for (int i = 0; i < n / 2; ++i)
            if (at(a, b, i) != at(a, b, n - 1 - i)) return false;
        return true;
    }

    char at(const std::string& a, const std::string& b, int i) {
        return i < std::ssize(a) ? a[i] : b[i - std::ssize(a)];
    }
};
