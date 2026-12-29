#pragma once

#include <iterator>
#include <string>
#include <vector>

class PalindromePartitioning {
public:
    std::vector<std::vector<std::string>> partition(const std::string& s) {
        std::vector<std::vector<std::string>> out;
        std::vector<std::string> path;
        backtrack(s, 0, path, out);
        return out;
    }

private:
    void backtrack(const std::string& s, int start, std::vector<std::string>& path,
                   std::vector<std::vector<std::string>>& out) {
        if (start == std::ssize(s)) {
            out.push_back(path);
            return;
        }
        for (int end = start; end < std::ssize(s); ++end) {
            if (isPalindrome(s, start, end)) {
                path.push_back(s.substr(start, end + 1 - start));
                backtrack(s, end + 1, path, out);
                path.pop_back();
            }
        }
    }

    static bool isPalindrome(const std::string& s, int l, int r) {
        while (l < r) {
            if (s[l++] != s[r--]) return false;
        }
        return true;
    }
};
