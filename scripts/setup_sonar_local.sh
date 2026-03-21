#!/usr/bin/env bash
set -euo pipefail

SONAR_URL="${SONAR_URL:-http://localhost:9000}"
SONAR_ADMIN_USER="${SONAR_ADMIN_USER:-admin}"
SONAR_ADMIN_PASSWORD="${SONAR_ADMIN_PASSWORD:-admin}"

echo "[1/4] Starting SonarQube services..."
docker compose up -d sonar-db sonarqube

echo "[2/4] Waiting for SonarQube to become UP..."
for _ in $(seq 1 180); do
  status_json=$(curl -fsS "${SONAR_URL}/api/system/status" 2>/dev/null || true)
  if [[ -n "${status_json}" ]]; then
    status=$(python3 - <<'PY' "$status_json"
import json,sys
try:
    print(json.loads(sys.argv[1]).get("status",""))
except Exception:
    print("")
PY
)
    if [[ "${status}" == "UP" ]]; then
      break
    fi
  fi
  sleep 2
done

final_status=$(curl -fsS "${SONAR_URL}/api/system/status" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("status",""))')
if [[ "${final_status}" != "UP" ]]; then
  echo "ERROR: SonarQube did not reach UP state (status=${final_status})."
  exit 1
fi

echo "[3/4] Generating local Sonar token..."
token_name="local-ci-$(date +%Y%m%d-%H%M%S)"
response=$(curl -fsS -u "${SONAR_ADMIN_USER}:${SONAR_ADMIN_PASSWORD}" -X POST \
  "${SONAR_URL}/api/user_tokens/generate" \
  --data-urlencode "name=${token_name}")

token=$(python3 - <<'PY' "$response"
import json,sys
print(json.loads(sys.argv[1]).get("token",""))
PY
)

if [[ -z "${token}" ]]; then
  echo "ERROR: Failed to generate Sonar token."
  echo "Response: ${response}"
  exit 1
fi

echo "[4/4] Writing .sonar.env..."
cat > .sonar.env <<EOF
SONAR_TOKEN=${token}
EOF

echo "Sonar local bootstrap complete."
echo "Token saved to .sonar.env"
echo "Next: make docker-sonar-scan"
