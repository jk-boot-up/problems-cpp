#pragma once

#include <iterator>
#include <string>
#include <vector>

class UncommonSubstring {
public:
    std::vector<std::string> shortestSubstrings(const std::vector<std::string>& arr) {
        std::vector<std::string> out(arr.size());
        for (int w = 0; w < std::ssize(arr); ++w) {
            out[w] = "";
            for (int length = 1; length <= std::ssize(arr[w]) && out[w].empty(); ++length) {
                for (int i = 0; i + length <= std::ssize(arr[w]); ++i) {
                    std::string part = arr[w].substr(i, length);
                    bool better = out[w].empty() || part.compare(out[w]) < 0;
                    if (better && isUncommon(arr, w, part)) out[w] = part;
                }
            }
        }
        return out;
    }

private:
    bool isUncommon(const std::vector<std::string>& arr, int own, const std::string& part) {
        for (int i = 0; i < std::ssize(arr); ++i)
            if (i != own && arr[i].find(part) != std::string::npos) return false;
        return true;
    }
};
