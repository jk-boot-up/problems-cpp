#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestStringChain {
public:
    int longestStrChain(const std::vector<std::string>& words) {
        std::vector<std::string> w = words;
        std::stable_sort(w.begin(), w.end(),
                         [](const std::string& a, const std::string& b) { return a.size() < b.size(); });
        std::vector<int> dp(w.size());
        int best = 0;
        for (int i = 0; i < std::ssize(w); ++i) {
            for (int j = 0; j < i; ++j)
                if (dp[j] > dp[i] && precedes(w[j], w[i])) dp[i] = dp[j];
            best = std::max(best, ++dp[i]);
        }
        return best;
    }

private:
    bool precedes(const std::string& a, const std::string& b) {
        if (std::ssize(a) + 1 != std::ssize(b)) return false;
        int i = 0;
        for (int j = 0; j < std::ssize(b) && i < std::ssize(a); ++j)
            if (a[i] == b[j]) ++i;
        return i == std::ssize(a);
    }
};
