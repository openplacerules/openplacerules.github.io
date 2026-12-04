#!/usr/bin/env bash
# Rebuilds the reference answers from lib/core.js, runs the Swift and Kotlin helpers against the live API,
# and compares them. Needs swift, kotlinc + java, and org.json on the classpath (ORGJSON=/path/to/json.jar).
set -euo pipefail
cd "$(dirname "$0")"
ORGJSON="${ORGJSON:-json.jar}"
node Reference.mjs > reference.json
rm -rf /tmp/opr-mobile-test && mkdir -p /tmp/opr-mobile-test
swiftc -swift-version 5 -parse-as-library ../swift/OpenPlaceRules.swift Dump.swift -o /tmp/opr-mobile-test/dump-swift
/tmp/opr-mobile-test/dump-swift points.json > swift.json
kotlinc ../kotlin/OpenPlaceRules.kt Dump.kt -cp "$ORGJSON" -include-runtime -d /tmp/opr-mobile-test/dump-kotlin.jar
java -cp "/tmp/opr-mobile-test/dump-kotlin.jar:$ORGJSON" DumpKt points.json > kotlin.json
python3 compare.py
