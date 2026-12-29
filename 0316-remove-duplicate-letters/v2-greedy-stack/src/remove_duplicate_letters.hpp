#pragma once

#include <iterator>
#include <string>
#include <vector>

class RemoveDuplicateLetters {
public:
    std::string removeDuplicateLetters(const std::string& s) {
        std::vector<int> last(128);
        for (int i = 0; i < std::ssize(s); ++i) last[s[i]] = i;
        std::vector<bool> used(128);
        std::string out;
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (used[c]) continue;
            while (!out.empty() && out.back() > c && last[out.back()] > i) {
                used[out.back()] = false;
                out.pop_back();
            }
            out += c;
            used[c] = true;
        }
        return out;
    }
};
