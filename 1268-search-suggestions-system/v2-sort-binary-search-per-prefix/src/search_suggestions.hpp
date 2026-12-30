#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <string>
#include <utility>
#include <vector>

class SearchSuggestions {
public:
    std::vector<std::vector<std::string>> suggestedProducts(const std::vector<std::string>& products,
                                                            const std::string& searchWord) {
        std::vector<std::string> sorted = products;
        std::sort(sorted.begin(), sorted.end());
        std::vector<std::vector<std::string>> out;
        for (int len = 1; len <= std::ssize(searchWord); ++len) {
            std::string prefix = searchWord.substr(0, len);
            int lo = 0, hi = std::ssize(sorted);
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (sorted[mid].compare(prefix) < 0) lo = mid + 1;
                else hi = mid;
            }
            std::vector<std::string> picks;
            for (int i = lo; i < std::ssize(sorted) && std::ssize(picks) < 3 && sorted[i].starts_with(prefix); ++i)
                picks.push_back(sorted[i]);
            out.push_back(std::move(picks));
        }
        return out;
    }
};
