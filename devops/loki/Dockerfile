FROM grafana/loki:3.1.0
COPY devops/loki/loki-config.yml /etc/loki/local-config.yaml
CMD ["-config.file=/etc/loki/local-config.yaml"]
