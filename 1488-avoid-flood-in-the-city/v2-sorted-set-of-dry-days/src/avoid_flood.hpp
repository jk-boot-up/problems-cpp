#pragma once

#include <iterator>
#include <optional>
#include <set>
#include <vector>

#include "my_hash_map.hpp"

class AvoidFlood {
public:
    std::vector<int> avoidFlood(const std::vector<int>& rains) {
        std::vector<int> out(rains.size());
        MyHashMap<int, int> lastRain;
        std::set<int> dryDays;
        for (int day = 0; day < std::ssize(rains); ++day) {
            int lake = rains[day];
            if (lake == 0) {
                dryDays.insert(day);
                out[day] = 1;
                continue;
            }
            out[day] = -1;
            if (std::optional<int> last = lastRain.get(lake)) {
                auto dry = dryDays.upper_bound(*last);  // the first dry day after the last rain
                if (dry == dryDays.end()) return {};
                out[*dry] = lake;
                dryDays.erase(dry);
            }
            lastRain[lake] = day;
        }
        return out;
    }
};
