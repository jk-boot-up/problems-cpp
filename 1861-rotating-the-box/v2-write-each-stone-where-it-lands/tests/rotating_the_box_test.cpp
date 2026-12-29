#include "../src/rotating_the_box.hpp"

#include <iterator>
#include <string>
#include <vector>

#include "check.hpp"

static RotatingTheBox solution;

static void check(const std::string& expected, const std::vector<std::string>& rows) {
    std::vector<std::string> in(rows.size());
    for (int i = 0; i < std::ssize(rows); ++i) in[i] = rows[i];
    std::string got;
    for (const std::string& r : solution.rotateTheBox(in)) {
        got += r;
        got += '/';
    }
    expectEqual(expected + "/", got);
}

TEST(examples) {
    check("./#/#", {"#.#"});
    check("#./##/**/..", {"#.*.", "##*."});
    check(".##/.##/##*/#*./#.*/#..", {"##*.*.", "###*..", "###.#."});
}
