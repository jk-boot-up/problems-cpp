#pragma once

#include <iterator>
#include <vector>

class FlowersInFullBloom {
public:
    std::vector<int> fullBloomFlowers(const std::vector<std::vector<int>>& flowers, const std::vector<int>& people) {
        std::vector<int> answer(people.size());
        for (int j = 0; j < std::ssize(people); ++j)
            for (const std::vector<int>& f : flowers)
                if (f[0] <= people[j] && people[j] <= f[1]) ++answer[j];
        return answer;
    }
};
