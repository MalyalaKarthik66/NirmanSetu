#!/bin/sh
set -eu
: "${API_HOST:?Render API hostname is required}"
: "${GAZETTE_HOST:?Render Gazette hostname is required}"

sed -e "s/API_TARGET/$API_HOST/" -e "s/GAZETTE_TARGET/$GAZETTE_HOST/" \
  /etc/prometheus/render-prometheus.yml > /tmp/render-prometheus.yml

exec /bin/prometheus --config.file=/tmp/render-prometheus.yml \
  --storage.tsdb.path=/prometheus --storage.tsdb.retention.time=3d \
  --web.listen-address=0.0.0.0:9090
