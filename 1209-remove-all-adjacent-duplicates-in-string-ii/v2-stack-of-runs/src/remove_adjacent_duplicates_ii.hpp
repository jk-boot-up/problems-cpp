#pragma once

#include <string>
#include <vector>

class RemoveAdjacentDuplicatesII {
public:
    std::string removeDuplicates(const std::string& s, int k) {
        struct Run {
            char letter;
            int count;
        };
        std::vector<Run> stack;
        for (char c : s) {
            if (!stack.empty() && stack.back().letter == c) {
                if (++stack.back().count == k) stack.pop_back();
            } else {
                stack.push_back({c, 1});
            }
        }
        std::string out;
        for (const Run& run : stack) out.append(run.count, run.letter);
        return out;
    }
};
