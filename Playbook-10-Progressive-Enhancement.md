# Playbook 10: Progressive Enhancement Patterns
> Operations | 28 min read | 5,500 words

Safe AI feature rollout strategies. Feature flags (0% to 100%), A/B testing, canary
deployments, graceful degradation, and automated rollback on failures.

## Key Topics

- Rollout phases: internal alpha through canary 1%, gradual 5%/25%/50%, to full 100%
- Feature flag implementation: percentage-based with allowlists, blocklists, time gating
- A/B testing framework: deterministic variant assignment, metric recording, significance
- Canary deployments: traffic routing, metric thresholds, automatic promotion or rollback
- Graceful degradation: simpler model, cached response, traditional method, reduced functionality
- Automated rollback: continuous error rate monitoring with configurable thresholds

## Summary

Rolling out AI features requires progressive enhancement strategies to minimize risk,
gather feedback, and ensure graceful degradation when things go wrong. The playbook
defines six rollout phases: internal alpha (1-2 days, employees only), canary at 1%
(1 day with close monitoring), gradual expansion at 5% (2 days), 25% (3 days), 50%
(3 days), and full 100% deployment. Five metrics must be monitored at every phase:
error rate (must stay below 1%), latency P95 (under 3 seconds), user satisfaction,
cost impact (under 10% increase), and rollback rate (under 5% of users).

The feature flag implementation provides deterministic, percentage-based rollout using
a hash of the user ID to ensure consistent assignment -- the same user always sees the
same variant. Flags support explicit allowlists and blocklists for targeted inclusion
or exclusion, time-based gating for scheduled launches (start/end dates), and
incremental rollout that can be automated (e.g., +5% every hour). The manager persists
flag configurations to a database and loads them on startup.

The A/B testing framework assigns users deterministically to control or treatment
groups based on configurable percentage splits. Per-user metrics (latency, quality,
cost) are recorded with variant labels and analyzed for statistical significance. A
practical example compares Claude Sonnet (control) against Ollama Llama 3.3 70B
(treatment) over 7 days, measuring latency (4,500ms vs 3,800ms), cost ($0.015 vs $0),
and quality (9.2 vs 8.5) to make data-driven migration decisions.

Canary deployments route a configured percentage of traffic to the new version by
updating load balancer weights, monitor Prometheus metrics for a specified duration,
then automatically promote (route to 100%) if healthy or roll back (route stable to
100%) if error rate or latency exceeds thresholds. The evaluation checks both error
rate (default: 1% maximum) and P95 latency (default: 3 seconds maximum) before making
a promotion decision.

Four graceful degradation strategies ensure features never fail completely. Falling
back to a simpler/cheaper model (Sonnet to Haiku) trades quality for availability.
Serving cached responses with a staleness indicator maintains functionality during API
outages. Reverting to traditional non-AI methods (e.g., Prettier instead of AI-powered
formatting) provides a reliable baseline. Reduced functionality mode operates with
fewer features but avoids total failure.

Automated rollback monitoring runs on a configurable interval (default: 1 minute),
continuously checking error rates against a threshold (default: 5%). When the threshold
is breached, all traffic routes back to the stable version and the team receives an
alert. After one hour of healthy operation, the monitor disengages automatically. The
rollout metrics dashboard provides a unified view of version, rollout percentage, error
rate, latency percentiles (P50/P95/P99), request count, and user satisfaction score.

## Related Playbooks

- [Cost Caps & Budget Management](Playbook-02-Cost-Caps)
- [Incident Debugging Playbook](Playbook-05-Incident-Debugging)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/10-progressive-enhancement)
