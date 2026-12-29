#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <utility>
#include <vector>

class SearchSuggestions {
public:
    std::vector<std::vector<std::string>> suggestedProducts(std::vector<std::string> products,
                                                            const std::string& searchWord) {
        std::sort(products.begin(), products.end());
        std::vector<std::vector<std::string>> out;
        for (int length = 1; length <= std::ssize(searchWord); ++length) {
            std::string prefix = searchWord.substr(0, length);
            std::vector<std::string> found;
            for (const std::string& product : products) {
                if (found.size() == 3) break;
                if (product.starts_with(prefix)) found.push_back(product);
            }
            out.push_back(std::move(found));
        }
        return out;
    }
};
