#pragma once

#include <iterator>
#include <vector>

class SuccessfulPairs {
public:
    std::vector<int> successfulPairs(const std::vector<int>& spells, const std::vector<int>& potions,
                                     long long success) {
        std::vector<int> pairs(spells.size());
        for (int i = 0; i < std::ssize(spells); ++i)
            for (int potion : potions)
                if (static_cast<long long>(spells[i]) * potion >= success) ++pairs[i];
        return pairs;
    }
};
