#!/usr/bin/env bash
# Offline fixture test of the Swift and Kotlin helpers: every unknown carries a reason (see unknown_reason_fixtures.json).
# Needs swiftc, kotlinc + java and org.json on the classpath (ORGJSON=/path/to/json.jar). No network.
set -euo pipefail
cd "$(dirname "$0")"
ORGJSON="${ORGJSON:-json.jar}"
rm -rf /tmp/opr-unknown-test && mkdir -p /tmp/opr-unknown-test
kotlinc ../kotlin/OpenPlaceRules.kt UnknownReasonTest.kt -cp "$ORGJSON" -include-runtime -d /tmp/opr-unknown-test/kotlin.jar 2>&1 | grep -v "^warning" || true
java -cp "/tmp/opr-unknown-test/kotlin.jar:$ORGJSON" UnknownReasonTestKt unknown_reason_fixtures.json
swiftc -swift-version 5 -parse-as-library ../swift/OpenPlaceRules.swift UnknownReasonTest.swift -o /tmp/opr-unknown-test/swift
/tmp/opr-unknown-test/swift unknown_reason_fixtures.json
