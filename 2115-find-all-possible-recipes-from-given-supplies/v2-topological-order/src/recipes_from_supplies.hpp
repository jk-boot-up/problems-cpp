#pragma once

#include <deque>
#include <iterator>
#include <string>
#include <vector>

#include "container_utils.hpp"
#include "my_hash_map.hpp"

class RecipesFromSupplies {
public:
    std::vector<std::string> findAllRecipes(const std::vector<std::string>& recipes,
                                            const std::vector<std::vector<std::string>>& ingredients,
                                            const std::vector<std::string>& supplies) {
        MyHashMap<std::string, std::vector<int>> usedBy;
        std::vector<int> missing(recipes.size());
        for (int i = 0; i < std::ssize(recipes); ++i) {
            missing[i] = std::ssize(ingredients[i]);
            for (const std::string& s : ingredients[i]) usedBy[s].push_back(i);
        }
        std::deque<std::string> ready(supplies.begin(), supplies.end());
        std::vector<std::string> made;
        while (!ready.empty()) {
            for (int i : usedBy.getOrDefault(takeFront(ready), {})) {
                if (--missing[i] > 0) continue;
                made.push_back(recipes[i]);
                ready.push_back(recipes[i]);
            }
        }
        return made;
    }
};
