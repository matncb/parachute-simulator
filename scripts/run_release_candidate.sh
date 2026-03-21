#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${SONAR_TOKEN:-}" ]]; then
  echo "ERROR: SONAR_TOKEN is required."
  echo "Usage: SONAR_TOKEN=<token> ./scripts/run_release_candidate.sh"
  exit 2
fi

make docker-release-candidate

echo
echo "Release candidate pipeline finished successfully."
echo "Artifacts:"
echo "- data/release_candidate_validation_baseline.json"
echo "- data/release_candidate_signoff.json"
