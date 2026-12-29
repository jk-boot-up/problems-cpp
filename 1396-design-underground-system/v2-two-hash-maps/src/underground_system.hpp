#pragma once

#include <string>

#include "my_hash_map.hpp"

class UndergroundSystem {
    struct Trip {
        std::string station;
        int time;
    };

    struct Stats {
        long long total = 0;
        int trips = 0;
    };

    MyHashMap<int, Trip> open;
    MyHashMap<std::string, Stats> stats;

public:
    void checkIn(int id, const std::string& stationName, int t) { open[id] = {stationName, t}; }

    void checkOut(int id, const std::string& stationName, int t) {
        const Trip& trip = open.at(id);
        Stats& s = stats[trip.station + "," + stationName];
        s.total += t - trip.time;
        ++s.trips;
        open.erase(id);
    }

    double getAverageTime(const std::string& startStation, const std::string& endStation) {
        const Stats& s = stats.at(startStation + "," + endStation);
        return static_cast<double>(s.total) / s.trips;
    }
};
