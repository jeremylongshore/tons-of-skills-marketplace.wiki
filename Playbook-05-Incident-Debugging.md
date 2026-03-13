# Playbook 05: Incident Debugging Playbook
> Operations | 25 min read | 5,000 words

SEV-1/2/3/4 incident response protocols. Log analysis, root cause investigation
(5 Whys, Fishbone), postmortem templates, and on-call procedures.

## Key Topics

- Incident classification: severity levels (SEV-1 through SEV-4) with response times
- Initial response protocol: first 5 minutes for SEV-1/SEV-2 incidents
- Common failure modes: rate limit exhaustion, agent timeout, memory leak, plugin crash loop
- Debugging techniques: binary search (git bisect), correlation analysis, distributed tracing
- Log analysis: structured parsing, analytics daemon integration, error pattern detection
- Root cause analysis: 5 Whys method, Fishbone (Ishikawa) diagrams, postmortem templates

## Summary

Debugging production incidents in multi-agent Claude Code workflows requires systematic
approaches to log analysis, root cause identification, and rapid remediation. The playbook
classifies incidents into four severity levels: SEV-1 (production down, immediate response),
SEV-2 (major degradation with 50%+ error rate, 15-minute response), SEV-3 (minor degradation
or single plugin failure, 1-hour response), and SEV-4 (cosmetic issues, 24-hour response).
Common incident types include API failures, rate limits, timeouts, memory leaks, plugin
crashes, data corruption, performance degradation, and authentication failures.

The initial response protocol covers three steps in the first five minutes. First, assess
impact by checking error rates, counting affected users, and querying service health
endpoints. Second, check obvious issues -- API connectivity (a test call to Claude Haiku),
disk space (alert above 90%), and memory exhaustion (heap usage above 90%). Third, stabilize
systems by restarting failed services, clearing corrupted caches, and applying emergency
rate limiting. A structured communication template keeps stakeholders informed with severity,
status, impact summary, actions taken, and next update timing.

Four common failure modes are diagnosed with specific symptoms, commands, and fixes. Rate
limit exhaustion (429 errors) is resolved with token bucket rate limiters. Agent timeouts
(300-second failures) are traced to excessive file inclusion -- overly broad glob patterns
matching node_modules. Memory leaks from unbounded caches are fixed with LRU caches. Plugin
crash loops from missing dependencies (e.g., PostgreSQL container down) require checking
upstream services before restarting.

Three debugging techniques help isolate root causes: binary search using `git bisect` to
find the exact breaking commit, correlation analysis to group failures by time window and
identify the most error-prone plugin, and distributed tracing with OpenTelemetry spans
for tracking requests across services. The log analysis section provides a structured log
parser that extracts timestamps, levels, components, and metadata from Claude Code logs.

Root cause analysis uses the 5 Whys method -- demonstrated through an agent timeout traced
step by step from the symptom (300s timeout) to the root cause (glob pattern `**/*` matching
500MB of node_modules). Fishbone diagrams categorize contributing factors across people,
process, technology, and environment. A complete postmortem template includes timeline, root
cause, contributing factors, what went well/poorly, prioritized action items with owners
and dates, and lessons learned.

## Related Playbooks

- [Multi-Agent Rate Limits](Playbook-01-Multi-Agent-Rate-Limits)
- [MCP Server Reliability](Playbook-03-MCP-Reliability)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/05-incident-debugging)
