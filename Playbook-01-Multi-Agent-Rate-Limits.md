# Playbook 01: Multi-Agent Rate Limits
> Cost | 14 min read | 2,800 words

Prevent API throttling in concurrent multi-agent systems. Token bucket algorithms,
sliding windows, priority queues, and backpressure handling for Claude API rate limits.

## Key Topics

- Anthropic Claude API rate limits by tier (Free, Build, Scale, Enterprise)
- Rate limit header tracking and real-time dashboard monitoring
- Prevention strategies: sequential execution, token bucket algorithm, adaptive concurrency
- Recovery patterns: exponential backoff with jitter, circuit breaker
- Production examples with real performance metrics
- Throughput comparison across strategies

## Summary

Managing API rate limits when orchestrating multiple Claude AI agents is critical for
building reliable, production-grade automation. A single multi-agent workflow with 5 agents
can exhaust Free tier limits (5 requests/minute) in 60 seconds. The playbook begins with
a detailed breakdown of Anthropic's rate limit tiers -- from Free (5 req/min, 40K tokens/min)
through Build (50 req/min, 100K tokens/min) to Scale (1,000 req/min, 2M tokens/min) -- and
demonstrates how quickly concurrent agents can saturate these limits.

The detection and monitoring section covers tracking rate limit information from API response
headers (`anthropic-ratelimit-requests-remaining`, `anthropic-ratelimit-tokens-remaining`)
and integrating with the analytics daemon WebSocket for real-time capacity warnings. A
`RateLimitTracker` class provides proactive throttling when capacity drops below 10%.

Three prevention strategies are presented with increasing sophistication. Sequential
execution with delays is the simplest approach (1.2s between requests), guaranteed to
avoid rate limits but slow. The token bucket algorithm provides the best balance of
simplicity and performance, allowing initial bursts of 50 requests before throttling to
a sustained rate. Adaptive concurrency control is self-optimizing -- it starts at 5
concurrent requests, gradually increases on success, and halves concurrency on rate limit
errors to find the optimal throughput.

Recovery patterns include exponential backoff with jitter (1s, 2s, 4s, 8s, 16s base
delays plus 30% random jitter) to prevent thundering herd problems, and circuit breakers
that stop attempting requests after 5 consecutive failures, automatically retrying after
60 seconds. The circuit breaker transitions through closed, open, and half-open states.

Production examples demonstrate real-world scale: a code review pipeline processing
258 plugins with 1,290 API calls completes in ~28 minutes with 99.8% success rate using
the token bucket strategy, and a multi-agent documentation generator runs 5 specialized
agents across 100 files (500 calls) in ~12 minutes with zero errors. Performance metrics
show that without any rate limiting, only 6% of requests succeed versus 100% with
token bucket or adaptive strategies. Cost analysis shows proper rate limiting saves
approximately $172/day in wasted retry costs at Build tier throughput.

## Related Playbooks

- [Cost Caps & Budget Management](Playbook-02-Cost-Caps)
- [Incident Debugging Playbook](Playbook-05-Incident-Debugging)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/01-multi-agent-rate-limits)
