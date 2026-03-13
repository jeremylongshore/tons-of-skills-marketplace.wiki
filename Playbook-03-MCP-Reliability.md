# Playbook 03: MCP Server Reliability
> Infrastructure | 18 min read | 3,500 words

Self-healing MCP servers with circuit breakers, exponential backoff, health checks,
and automatic recovery. Production-grade Model Context Protocol implementations.

## Key Topics

- MCP architecture overview and server lifecycle (tool registration, execution, transport)
- Health check strategies: internal health endpoints and watchdog processes
- Connection management: database pooling and request timeout management
- Error handling: graceful degradation with fallback behavior, circuit breaker pattern
- Monitoring and observability: metrics collection for latency, error rate, and throughput
- Production deployment with Docker HEALTHCHECK and PM2 process manager

## Summary

Building reliable MCP (Model Context Protocol) servers is critical for production Claude
Code deployments. MCP enables Claude to interact with external tools and data sources
through a standardized interface -- servers run as subprocesses communicating via stdio
(standard input/output). The Claude Code Plugins Marketplace includes 6 MCP servers among
its 258 plugins, including `project-health-auditor` and `conversational-api-debugger`.
A key challenge is that MCP has no built-in health checks or monitoring, making
reliability engineering essential.

Two health check strategies are provided. Internal health endpoints verify database
connectivity, external API availability, and memory usage (with a 512MB heap limit)
every 30 seconds, exposed as a `health-check` tool that Claude can invoke. A watchdog
process monitors the MCP server subprocess and automatically restarts it on exit or
error, with a sliding window that allows up to 5 restarts within 60 seconds before
giving up entirely.

Connection management covers database connection pooling with configurable min/max
connections (1-5 by default) and automatic release via try/finally blocks to prevent
connection leaks. Request timeout management wraps all external operations with
aggressive timeouts (30 seconds maximum), returning structured error responses rather
than hanging indefinitely.

Error handling centers on graceful degradation -- every tool should have a primary
method and a fallback. The project-health-auditor plugin demonstrates this: when full
AST analysis fails (6% of requests due to missing dependencies or oversized codebases),
it falls back to simple pattern-based scanning, with a 78% cache hit rate for previously
analyzed projects. The circuit breaker pattern isolates external API failures, opening
after 3 consecutive failures and requiring 2 successful half-open attempts before closing.

The monitoring section provides a `MetricsCollector` class that tracks per-tool call
counts, error rates, average latency, and P95 latency. Production deployment uses Docker
containers with HEALTHCHECK directives and PM2 ecosystem configuration for automatic
restarts, memory limits (512M), and structured logging. A critical best practice: MCP
servers must only use stdout for protocol messages -- all logging must go to stderr.

## Related Playbooks

- [Multi-Agent Rate Limits](Playbook-01-Multi-Agent-Rate-Limits)
- [Cost Caps & Budget Management](Playbook-02-Cost-Caps)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/03-mcp-reliability)
