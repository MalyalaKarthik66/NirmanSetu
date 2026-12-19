FROM prom/prometheus:v2.53.0
COPY devops/prometheus/render-prometheus.yml /etc/prometheus/render-prometheus.yml
COPY devops/prometheus/render-entrypoint.sh /etc/prometheus/render-entrypoint.sh
ENTRYPOINT ["/bin/sh", "/etc/prometheus/render-entrypoint.sh"]
