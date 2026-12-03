#!/bin/sh

set -e

cd $(dirname $(cd $(dirname $0) && pwd))

export PYTHONPATH=".:$PYTHONPATH"

poetry run python apps/$1.py update
