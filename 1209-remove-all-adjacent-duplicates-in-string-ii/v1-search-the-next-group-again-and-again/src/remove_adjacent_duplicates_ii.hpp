#pragma once

#include <iterator>
#include <string>

class RemoveAdjacentDuplicatesII {
public:
    std::string removeDuplicates(const std::string& s, int k) {
        std::string text = s;
        int start;
        while ((start = findGroup(text, k)) >= 0) text.erase(start, k);
        return text;
    }

private:
    int findGroup(const std::string& text, int k) {
        int run = 0;
        for (int i = 0; i < std::ssize(text); ++i) {
            run = i > 0 && text[i] == text[i - 1] ? run + 1 : 1;
            if (run == k) return i - k + 1;
        }
        return -1;
    }
};
