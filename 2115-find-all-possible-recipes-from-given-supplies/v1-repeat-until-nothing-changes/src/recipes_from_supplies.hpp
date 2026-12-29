#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"

class RecipesFromSupplies {
public:
    std::vector<std::string> findAllRecipes(const std::vector<std::string>& recipes,
                                            const std::vector<std::vector<std::string>>& ingredients,
                                            const std::vector<std::string>& supplies) {
        MyHashSet<std::string> have;
        for (const std::string& s : supplies) have.insert(s);
        std::vector<std::string> made;
        for (bool changed = true; changed;) {
            changed = false;
            for (int i = 0; i < std::ssize(recipes); ++i) {
                if (have.contains(recipes[i])) continue;
                bool all = true;
                for (const std::string& s : ingredients[i]) all &= have.contains(s);
                if (!all) continue;
                have.insert(recipes[i]);
                made.push_back(recipes[i]);
                changed = true;
            }
        }
        return made;
    }
};
