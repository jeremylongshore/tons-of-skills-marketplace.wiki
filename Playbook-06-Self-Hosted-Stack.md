# Playbook 06: Self-Hosted Stack Setup
> Infrastructure | 28 min read | 5,500 words

Full infrastructure deployment with Docker/Kubernetes. Ollama, PostgreSQL, Redis,
Prometheus, Grafana, Nginx -- complete production stack with monitoring and backups.

## Key Topics

- Architecture overview: 7-component stack with ports, storage needs (~191GB total)
- Complete Docker Compose configuration with health checks and GPU passthrough
- Kubernetes deployment: Ollama, PostgreSQL StatefulSet, Prometheus with ConfigMap
- Monitoring: Prometheus scrape configs, alert rules, Grafana dashboard JSON
- Backup strategies: automated daily PostgreSQL dumps, Redis snapshots, S3 upload
- Security hardening: UFW firewall, Let's Encrypt SSL, database security, Terraform/Ansible

## Summary

Building a complete self-hosted AI infrastructure eliminates cloud dependencies, ensures
data privacy, and provides full control. The architecture comprises seven components:
Ollama for local LLM inference (port 11434, 100GB storage), Analytics Daemon for real-time
monitoring (ports 3333/3456, 10GB), PostgreSQL for persistent data (port 5432, 50GB),
Redis for caching with LRU eviction (port 6379, 5GB), Prometheus for metrics with 30-day
retention (port 9090, 20GB), Grafana for dashboards (port 3000, 5GB), and Nginx as a
reverse proxy with SSL termination (ports 80/443, 1GB). Total minimum storage is ~191GB.

The Docker Compose configuration provides a production-ready single-file deployment. Ollama
gets NVIDIA GPU passthrough with health checks polling `/api/tags`. PostgreSQL uses Alpine
images with `pg_isready` health checks and a mounted backup volume. Redis runs with
append-only persistence, a 2GB memory limit, and LRU eviction. Prometheus scrapes all
services at 15-second intervals with 30-day TSDB retention. Grafana provisions dashboards
and datasources from mounted directories. Nginx handles HTTPS redirect, TLS 1.2/1.3, and
reverse proxying including WebSocket upgrade headers for the analytics daemon. An automated
backup container runs daily PostgreSQL dumps, Redis RDB snapshots, and analytics archives
with 7-day rotation and optional S3 sync.

For production scale, Kubernetes manifests cover Ollama deployments with GPU resource limits,
16GB memory requests, liveness probes, and 100GB PersistentVolumeClaims on fast-SSD storage
classes. PostgreSQL runs as a StatefulSet with secrets-based credentials and 50GB volume
claims. Prometheus uses a ConfigMap for scrape configuration targeting all services. Scaling
strategies include load-balanced Ollama with 5 GPU replicas and sticky client sessions, and
PostgreSQL high availability using Patroni with 3 replicas for automatic failover.

Monitoring uses Prometheus alert rules for high error rates (>5% over 5 minutes), Ollama
downtime (1 minute), high memory usage (>90% for 5 minutes), and PostgreSQL failures.
Grafana dashboards track LLM requests/sec, error rate, response latency P95, GPU
utilization, and database connections. Security hardening covers UFW firewall rules
(blocking direct service ports, allowing only 80/443), Let's Encrypt SSL with auto-renewal
cron, PostgreSQL hardening (read-only users, disabled remote root, SSL enforcement), and
infrastructure-as-code with Terraform for provisioning and Ansible for configuration.

## Related Playbooks

- [Ollama Migration Guide](Playbook-04-Ollama-Migration)
- [MCP Server Reliability](Playbook-03-MCP-Reliability)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/06-self-hosted-stack)
