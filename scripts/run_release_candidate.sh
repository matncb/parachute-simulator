#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${SONAR_TOKEN:-}" ]] && [[ -f .sonar.env ]]; then
  SONAR_TOKEN="$(grep '^SONAR_TOKEN=' .sonar.env | head -n1 | cut -d '=' -f2-)"
  export SONAR_TOKEN
fi

if [[ -z "${SONAR_TOKEN:-}" ]]; then
  echo "ERROR: SONAR_TOKEN is required (env var or .sonar.env)."
  echo "Run: make sonar-bootstrap-local"
  exit 2
fi

make docker-release-candidate

echo
echo "Release candidate pipeline finished successfully."
echo "Artifacts:"
echo "- data/release_candidate_validation_baseline.json"
echo "- data/release_candidate_signoff.json"
