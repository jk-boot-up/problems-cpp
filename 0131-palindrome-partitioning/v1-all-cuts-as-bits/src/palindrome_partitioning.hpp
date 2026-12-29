#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class PalindromePartitioning {
public:
    std::vector<std::vector<std::string>> partition(const std::string& s) {
        int gaps = std::ssize(s) - 1;
        std::vector<std::vector<std::string>> out;
        for (int cuts = (1 << gaps) - 1; cuts >= 0; --cuts) {
            std::vector<std::string> parts;
            int start = 0;
            for (int i = 0; i <= gaps; ++i) {
                if (i < gaps && (cuts >> (gaps - 1 - i) & 1) == 0) continue;
                parts.push_back(s.substr(start, i + 1 - start));
                start = i + 1;
            }
            if (std::all_of(parts.begin(), parts.end(), isPalindrome)) out.push_back(parts);
        }
        return out;
    }

private:
    static bool isPalindrome(const std::string& p) { return std::equal(p.begin(), p.end(), p.rbegin()); }
};
