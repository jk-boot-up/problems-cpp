#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class AvoidFlood {
public:
    std::vector<int> avoidFlood(const std::vector<int>& rains) {
        std::vector<int> out(rains.size());
        MyHashMap<int, int> lastRain;
        for (int day = 0; day < std::ssize(rains); ++day) {
            int lake = rains[day];
            if (lake == 0) continue;
            out[day] = -1;
            std::optional<int> last = lastRain.get(lake);
            lastRain[lake] = day;
            if (!last) continue;
            int dry = *last;
            while (dry < day && out[dry] != 0) ++dry;
            if (dry == day) return {};
            out[dry] = lake;
        }
        std::replace(out.begin(), out.end(), 0, 1);
        return out;
    }
};
