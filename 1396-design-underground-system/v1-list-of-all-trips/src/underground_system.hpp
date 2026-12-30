#pragma once

#include <iterator>
#include <string>
#include <vector>

class UndergroundSystem {
    struct Trip {
        int id;
        std::string from;
        int begin;
        std::string to;
        int end = -1;  // still travelling
    };

    std::vector<Trip> trips;

public:
    void checkIn(int id, const std::string& stationName, int t) { trips.push_back({id, stationName, t, "", -1}); }

    void checkOut(int id, const std::string& stationName, int t) {
        int i = std::ssize(trips) - 1;
        while (trips[i].id != id) --i;
        trips[i].to = stationName;
        trips[i].end = t;
    }

    double getAverageTime(const std::string& startStation, const std::string& endStation) {
        long long total = 0, count = 0;
        for (const Trip& trip : trips) {
            if (trip.end < 0 || trip.from != startStation || trip.to != endStation) continue;
            total += trip.end - trip.begin;
            ++count;
        }
        return static_cast<double>(total) / count;
    }
};
