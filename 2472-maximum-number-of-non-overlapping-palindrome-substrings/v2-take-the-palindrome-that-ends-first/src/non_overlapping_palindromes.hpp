#pragma once

#include <iterator>
#include <string>

class NonOverlappingPalindromes {
public:
    int maxPalindromes(const std::string& s, int k) {
        int count = 0, free = 0;
        for (int end = k; end <= std::ssize(s); ++end) {
            if (!palindrome(s, end - k, end - 1, free) && !palindrome(s, end - k - 1, end - 1, free)) continue;
            ++count;
            free = end;
        }
        return count;
    }

private:
    bool palindrome(const std::string& s, int i, int j, int free) {
        if (i < free) return false;
        while (i < j && s[i] == s[j]) {
            ++i;
            --j;
        }
        return i >= j;
    }
};
