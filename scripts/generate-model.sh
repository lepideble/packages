#!/bin/sh

set -e

cd $(dirname $(cd $(dirname $0) && pwd))

poetry run xsdata generate --package lib.model https://docs.0install.net/specifications/feed.xsd
