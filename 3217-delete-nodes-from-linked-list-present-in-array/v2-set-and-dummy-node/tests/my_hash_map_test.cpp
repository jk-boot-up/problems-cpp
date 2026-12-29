#include "../src/my_hash_map.hpp"

#include <string>

#include "../src/my_hash_set.hpp"
#include "check.hpp"

TEST(putGetOverwriteErase) {
    MyHashMap<std::string, int> map;
    expectTrue(map.put("a", 1));
    expectFalse(map.put("a", 2));
    expectEqual(2, map.at("a"));
    expectEqual(2, map.get("a"));
    expectTrue(map.contains("a"));
    expectTrue(map.erase("a"));
    expectFalse(map.contains("a"));
    expectFalse(map.erase("a"));
    expectTrue(map.get("a") == std::nullopt);
    expectTrue(map.find("a") == nullptr);
    expectThrows([&] { map.at("a"); });
    expectTrue(map.empty());
}

TEST(survivesResizingAndCollisions) {
    MyHashMap<int, int> map;
    for (int i = 0; i < 10'000; ++i) map.put(i * 64, i);  // multiples of 64 share low bits
    expectEqual(10'000, map.size());
    for (int i = 0; i < 10'000; ++i) expectEqual(i, map.at(i * 64));
    for (int i = 0; i < 10'000; i += 2) map.erase(i * 64);
    expectEqual(5'000, map.size());
    expectFalse(map.contains(0));
    expectEqual(1, map.at(64));
}

TEST(indexOperatorInsertsDefault) {
    MyHashMap<std::string, int> map;
    ++map["x"];
    map["x"] += 2;
    expectEqual(3, map["x"]);
    expectEqual(7, map.getOrDefault("y", 7));
    expectFalse(map.putIfAbsent("x", 9));
    expectTrue(map.putIfAbsent("z", 0));
    expectEqual(2, map.keys().size());  // x and z
    int sum = 0;
    for (const auto& e : map) sum += e.value;
    expectEqual(3, sum);
}

TEST(copyAndMove) {
    MyHashMap<int, std::string> map;
    map[1] = "one";
    MyHashMap<int, std::string> copy = map;
    copy[1] = "uno";
    expectEqual("one", map.at(1));
    MyHashMap<int, std::string> moved = std::move(copy);
    expectEqual("uno", moved.at(1));
}

TEST(hashSet) {
    MyHashSet<char> set;
    expectTrue(set.insert('a'));
    expectFalse(set.insert('a'));
    expectTrue(set.contains('a'));
    expectTrue(set.erase('a'));
    expectFalse(set.contains('a'));
    expectEqual(0, set.size());
}
