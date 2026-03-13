# Playbook 04: Ollama Migration Guide
> Infrastructure | 23 min read | 4,500 words

Switch from OpenAI/Anthropic to self-hosted LLMs. Complete migration path: local setup,
prompt translation, performance benchmarks, and cost analysis.

## Key Topics

- Cloud LLM cost comparison (Claude, GPT-4, Ollama) with real monthly figures
- Model selection guide: 6 top Ollama models with quality benchmarks and hardware needs
- Performance benchmarks: latency, tokens/sec, and quality comparisons (MT-Bench, HumanEval)
- Total cost of ownership analysis over 3 years with break-even calculation
- Privacy and compliance benefits: GDPR, HIPAA, SOC 2, government, and finance
- Migration strategies: gradual rollout, feature-based, and hybrid architecture

## Summary

Migrating from cloud-based LLM APIs to self-hosted Ollama deployments can reduce costs
by 90%+, eliminate API rate limits, and ensure data privacy. For 100,000 requests/month,
Claude 3.5 Sonnet costs $450/month and GPT-4 Turbo costs $1,100/month, while Ollama
costs $0/month in API fees. The playbook also identifies when migration is not appropriate:
workloads under 10,000 requests/month, requirements for cutting-edge capabilities, lack
of GPU infrastructure, or need for enterprise SLAs.

The model selection guide covers six top Ollama models with quality comparisons against
Claude. Llama 3.3 70B reaches 85% of Claude 3.5 Sonnet quality (MT-Bench 8.5 vs 9.0)
for general tasks. Qwen 2.5 Coder 32B achieves 89% HumanEval pass rate (vs Claude's 92%)
and runs at 125 tokens/sec on an RTX 4090, nearly 3x Claude's API speed. Hardware
requirements range from budget (RTX 3060, 12GB VRAM for 7-8B models) through production
(RTX 4090, 24GB VRAM) to enterprise (NVIDIA A100/H100 for multiple simultaneous 70B
models at $10K-30K one-time investment).

Over three years, total cost of ownership including a $3,600 hardware investment and
$600/year operating costs yields $10,800 in savings versus Claude -- a 67% reduction
with a 12-month break-even point. At scale (1B tokens/year), savings reach 97%
($17,400/year). The privacy section maps compliance benefits across frameworks: GDPR
(full data residency control), HIPAA (on-premises compliant without BAA), SOC 2
(self-certified), government (air-gapped capable), and finance (internal-only PCI DSS).
A healthcare company example shows $8,000/month savings plus eliminated HIPAA risk.

Three migration strategies accommodate different risk tolerances. Gradual rollout starts
at 5% canary traffic, expanding to 25%, 75%, and 100% over 7 weeks with quality monitoring
at each stage. Feature-based migration routes simple tasks (code completion, summarization,
chat) to Ollama while keeping Claude for complex reasoning and creative work. Hybrid
architecture uses Ollama for cost-sensitive batch workloads and development iterations while
reserving Claude for high-stakes production use. Production deployment covers Docker with
GPU passthrough, Docker Compose, Kubernetes with GPU scheduling, and round-robin load
balancing across multiple Ollama instances.

## Related Playbooks

- [Cost Caps & Budget Management](Playbook-02-Cost-Caps)
- [MCP Server Reliability](Playbook-03-MCP-Reliability)

---

[Read full playbook on tonsofskills.com ->](https://tonsofskills.com/playbooks/04-ollama-migration)
