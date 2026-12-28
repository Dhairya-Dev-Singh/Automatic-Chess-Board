#!/bin/sh
# Alternative validation with Arduino-ESP32 4.0.0 already installed via Arduino IDE.
set -eu
cd "$(dirname "$0")/.."
cli="${ARDUINO_CLI:-arduino-cli}"
if ! command -v "$cli" >/dev/null; then
    cli='/Applications/Arduino IDE.app/Contents/Resources/app/lib/backend/resources/arduino-cli'
fi
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/Gambit"
cp src/*.cpp src/*.h "$tmp/Gambit/"
touch "$tmp/Gambit/Gambit.ino"
"$cli" compile --fqbn esp32:esp32:esp32 --build-path "$PWD/.pio/arduino-build" --jobs 4 "$tmp/Gambit"
