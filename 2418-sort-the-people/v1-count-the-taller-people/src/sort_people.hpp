#pragma once

#include <iterator>
#include <string>
#include <vector>

class SortPeople {
public:
    std::vector<std::string> sortPeople(const std::vector<std::string>& names, const std::vector<int>& heights) {
        std::vector<std::string> out(names.size());
        for (int i = 0; i < std::ssize(names); ++i) {
            int taller = 0;
            for (int h : heights)
                if (h > heights[i]) ++taller;
            out[taller] = names[i];
        }
        return out;
    }
};
