#include "../src/simplify_path.hpp"

#include <string>

#include "check.hpp"

static SimplifyPath solution;

static void simplifies(const std::string& path, const std::string& expected) {
    expectEqual(expected, solution.simplifyPath(path));
}

TEST(simplifiesTable) {
    simplifies("/home/", "/home");
    simplifies("/home//foo/", "/home/foo");
    simplifies("/home/user/Documents/../Pictures", "/home/user/Pictures");
    simplifies("/../", "/");
    simplifies("/.../a/../b/c/../d/./", "/.../b/d");
    simplifies("/a/./b/../../c/", "/c");
}
