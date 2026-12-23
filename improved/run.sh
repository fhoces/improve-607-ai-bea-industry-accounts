#!/bin/sh
# Downloads the inputs (about 3 MB) and runs the chain. A few seconds of computing.
set -e
cd "$(dirname "$0")"
mkdir -p out
python3 code/fetch.py
python3 -W ignore code/ai_use.py > /dev/null
python3 -W ignore code/panel.py > /dev/null
python3 -W ignore code/checks.py
python3 -W ignore code/second_check.py
