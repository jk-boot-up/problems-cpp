#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <string>

class PalindromePartitioningII {
public:
    int minCut(const std::string& s) { return cuts(s, 0); }

private:
    int cuts(const std::string& s, int from) {
        if (palindrome(s, from, static_cast<int>(s.size()) - 1)) return 0;
        int best = INT_MAX;
        for (int end = from; end < std::ssize(s) - 1; ++end)
            if (palindrome(s, from, end)) best = std::min(best, 1 + cuts(s, end + 1));
        return best;
    }

    bool palindrome(const std::string& s, int i, int j) {
        while (i < j)
            if (s[i++] != s[j--]) return false;
        return true;
    }
};
