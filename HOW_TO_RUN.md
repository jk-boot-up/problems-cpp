# How to run the C++ LeetCode collection

The collection has 1,100 problems with 2,266 versions. Every version (`v1-…`, `v2-…`) is a project of its own and has its own guide, `HOW_TO_RUN.md`, `.html` and `.pdf`, with its exact commands and the output to expect. This guide shows how to run any of them.

## Step 1: Check the tools

You need a C++ compiler with C++20 support (GCC 11, Clang 14 or newer) and `make`. Nothing else has to be installed.

* **macOS:** `xcode-select --install`
* **Ubuntu / Debian:** `sudo apt install g++ make`
* **Windows:** run `wsl --install` once, open Ubuntu, and continue there as on Ubuntu.

Check that both are available:

```bash
c++ --version
make --version
```

## Step 2: Get the collection

```bash
git clone https://github.com/jk-boot-up/problems-cpp.git
cd problems-cpp
```

## Step 3: Choose a problem

Open `index.html` in a browser. You can search it, filter it and follow the best order for learning. Each version links to its project and to its animation (the triangle).

```bash
open index.html        # macOS
xdg-open index.html    # Linux
explorer.exe .         # Windows (WSL): opens the folder
```

## Step 4: Run one version

Go to the folder of the version and start `make`. It builds and runs the tests:

```bash
cd 0001-two-sum/v2-one-pass-hash-map
make
```

Every test is listed with `PASSED` or `FAILED`. Go back to the main folder:

```bash
cd ../..
```

## Step 5: Run all versions of a problem

In the main folder, name one or more problems by their number (needs Python 3):

```bash
make test ONLY='0001-*'
make test ONLY='0001-* 0015-*'
```

The last line shows how many projects passed, for example `2 of 2 projects passed`. The output of a project is shown only if it fails.

## Step 6: Run everything

```bash
make test
```

This takes about 20 minutes on a laptop with 8 cores. `make test JOBS=4` leaves some of them free.

## Step 7: Look for memory errors

Run `make sanitize` in the folder of a version, or test whole problems from the main folder:

```bash
python3 tools/test_all.py --target sanitize '0001-*'
```

## Step 8: Check the animations

To watch an animation, open `animation/index.html` of any version. To play all steps of several animations automatically, install Node.js and then Playwright once:

```bash
npm install --no-save playwright
npx playwright install chromium
node tools/check_animations.js 0001-two-sum/v*
```

## Step 9: Change or add a problem

Edit its definition in `tools/problems/`, not the problem folder, and generate the projects again:

```bash
python3 tools/generate.py 1
make test ONLY='0001-*'
```

## Step 10: Clean up

This removes the build output of all projects:

```bash
make clean
```

## If something does not work

* **`c++: command not found` or `make: command not found`:** install the tools from step 1 and open a new terminal.
* **An error about `-std=c++20`, or `std::ssize` is unknown:** the compiler is too old. Name a newer one, for example `make clean` and then `make CXX=g++-13`.
* **`No rule to make target` or `No targets specified`:** the terminal is in the wrong folder. Go back to step 2.
* **A test says `FAILED`:** the line above it shows the file, the line, the expected and the actual value.
