#!/bin/bash

export PYTHONPATH="$PWD/src:$PYTHONPATH"
poetry run python3 src/indigo_detector/run.py