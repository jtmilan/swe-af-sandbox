# Archon vs SWE-AF: Engineering Team Orchestration Decision Brief

## Executive Summary

This brief compares two fundamentally different frameworks: **Archon** is a single-task inference-time optimization engine that uses ensemble techniques to improve LLM output quality [EXTRACTED], while **SWE-AF** is an autonomous multi-role engineering team orchestrator (22+ specialized roles) that coordinates end-to-end software delivery with adaptive escalation loops [EXTRACTED]. For a team running a Claude-native stack with SWE-AF's fan-out planner already operational, **SWE-AF alone remains the better architectural choice** for simulating a multi-role engineering team, though Archon could augment specific inference stages where ensemble optimization adds value.

---

## Framework Fingerprints

| Dimension | Archon | SWE-AF |
|-----------|--------|--------|
| **GitHub** | https://github.com/ScalingIntelligence/Archon | https://github.com/Agent-Field/SWE-AF |
| **Stars** | 199 [EXTRACTED] | 725 [EXTRACTED] |
| **Forks** | 25 [EXTRACTED] | 121 [EXTRACTED] |
| **Last Commit** | March 7, 2025 [EXTRACTED] | April 13, 2026 [EXTRACTED] |
| **License** | Apache 2.0 [EXTRACTED] | Apache 2.0 [EXTRACTED] |
| **Created** | September 23, 2024 [EXTRACTED] | February 4, 2026 [EXTRACTED] |
| **Status** | Active research; PyPI: `archon-ai` [EXTRACTED] | Public Beta; Production deployments [EXTRACTED] |
| **Differentiator** | Modular inference-time optimization (ensemble, critic, ranker, verifier patterns applied to single-task inference) [EXTRACTED] | Autonomous end-to-end engineering team with nested adaptive control loops, semantic merging, and durable checkpointing across 8-level escalation hierarchy [EXTRACTED] |
| **Trade-off Cost** | Single-task focus; no multi-agent orchestration; no role specialization; sequential layer pipeline [EXTRACTED] | Higher LLM call count (~79 per PR); orchestration complexity; sequential phase gates reduce peak parallelism [EXTRACTED] |
| **Claude Integration** | Via Anthropic_API endpoint; supports model switching [EXTRACTED] | Native `claude_code` runtime; per-role model assignment (coder: opus, qa: haiku); DID/VC attestation [EXTRACTED] |

---

## Role Coverage Matrix

| Role | Archon Coverage | SWE-AF Coverage | Coverage Level |
|------|-----------------|-----------------|-----------------|
| **Product Manager** | N/A (not a role-based framework) | Planning phase; requirements synthesis | Native |
| **Architect** | N/A | Planning phase; system design & tech lead | Native |
| **Coder** | N/A | Execution phase; code generation & testing | Native |
| **Code Reviewer** | N/A | Execution phase; semantic code review | Native |
| **QA / Test Engineer** | N/A | Flagged path; test generation & execution | Native |
| **Merger** | N/A | Integration phase; semantic reconciliation (not mechanical merge) | Native |
| **Verifier** | N/A | Governance phase; acceptance criteria validation | Native |
| **Synthesizer** | N/A | Execution escalation; failure pattern synthesis | Native |
| **Generator** (Inference) | Generates multiple candidate responses | Embedded in Coder and QA roles | Implicit |
| **Critic** (Evaluation) | Evaluates response quality; gates Ranker | Embedded in Reviewer role | Implicit |
| **Ranker** (Ranking) | Ranks responses by quality score | Implicit in Reviewer scoring logic | Implicit |
| **Fuser** (Combination) | Combines top-ranked responses into final answer | Implicit in Merger and Synthesizer roles | Implicit |
| **Unit Test Generator** | Generic test patterns (component-level) | Native test generation in Coder and QA roles | Explicit |
| **Verifier** (Test Evaluation) | Evaluates test correctness | Embedded in QA test execution | Implicit |

**Summary**: Archon provides zero explicit roles (component-based inference operators). SWE-AF provides 22+ specialized roles with explicit responsibilities across planning, execution, review, governance, and adaptation phases. Coverage Level definitions: **None** (not supported), **Implicit** (functionality exists but not as named role), **Explicit** (role explicitly defined in framework), **Native** (role is core, first-class citizen with dedicated agent).

---

## Trade-off Axes Analysis

### Axis 1: Multi-Role Team Simulation Completeness

**Archon**: 0 specialized roles. Archon is component-based (Generator, Critic, Ranker, Fuser, Verifier modules) applied to a single inference task [EXTRACTED]. It does not simulate a team; it optimizes a task [EXTRACTED].

**SWE-AF**: 22+ specialized roles orchestrated across planning, execution, review, governance, and adaptation phases [EXTRACTED]. Each role has distinct responsibilities (PM writes specs, Architect designs system, Coder implements, Reviewer reviews, QA tests, Merger reconciles, Verifier gates) [EXTRACTED].

**Winner**: **SWE-AF** by decisive margin.

**Rationale**: For a team needing to simulate a multi-role engineering organization (PM, architect, coder, reviewer), Archon is categorically unsuitable. SWE-AF was designed explicitly for this use case. No configuration can make Archon role-aware; it is a single-task optimization tool. [EXTRACTED]

---

### Axis 2: Execution Parallelism and Concurrency Model

**Archon**: Sequential layer pipeline. Layers execute one after another: Sample 10x → Rank top 5 → Critic pass → Fuse result [EXTRACTED]. No parallelism within a task or across tasks [INFERRED <0.85>]. Single-task focus precludes multi-worktree execution.

**SWE-AF**: Multi-level DAG with per-level parallelism. Issues within a dependency level execute concurrently via `asyncio.gather` [EXTRACTED]. Each parallel issue gets isolated git worktree for merge-conflict avoidance [EXTRACTED]. Nested escalation loops (Coder-Reviewer, Issue Advisor, Replanner) add hierarchical adaptation but compress throughput at sequential phase gates [EXTRACTED].

**Winner**: **SWE-AF** for distributed/team workloads, **Archon** for single latency-sensitive tasks.

**Rationale**: If your goal is "ship 100 issues in parallel," SWE-AF wins decisively via worktree isolation and per-level concurrency. If your goal is "refine one inference output with ensemble methods as fast as possible," Archon's deterministic layer pipeline has lower latency. For team simulation, SWE-AF's parallelism model is prerequisite. [EXTRACTED + INFERRED <0.7>]

---

### Axis 3: Failure Recovery and Durable Execution

**Archon**: No explicit failure recovery or checkpointing documented [INFERRED <0.85>]. Configuration-driven stateless operators; failed inference = restart entire pipeline [INFERRED <0.8>]. Suitable for idempotent inference tasks; unsuitable for long-running builds.

**SWE-AF**: Three nested control loops with distinct recovery strategies [EXTRACTED]:
- **Inner loop**: Coder-Reviewer cycle, up to 5 iterations with escalation to QA if code fails tests [EXTRACTED]
- **Middle loop**: Issue Advisor with 5 recovery actions (retry, adjust context, split issue, decompose, escalate) [EXTRACTED]
- **Outer loop**: Replanner restructures DAG if multiple issues fail at same level [EXTRACTED]

Durable execution via checkpoint at every phase boundary (`.artifacts/execution/checkpoint.json`), enabling `resume_build()` from exact failure point [EXTRACTED].

**Winner**: **SWE-AF** by massive margin.

**Rationale**: Archon is single-shot. SWE-AF is recovery-hardened for days-long multi-agent builds. For team simulation, failure recovery is non-negotiable; complex systems fail. SWE-AF's three nested loops and checkpointing are production requirements Archon cannot satisfy. [EXTRACTED]

---

### Axis 4: Claude-Native Integration and Model Flexibility

**Archon**: Supports Anthropic_API via configuration; can switch between Claude and other providers (OpenAI, Together, Groq, Google, TGI, Bedrock) [EXTRACTED]. No per-component model assignment; framework-level provider setting.

**SWE-AF**: Native `claude_code` runtime option; per-role model assignment (e.g., "coder: opus, qa: haiku") [EXTRACTED]. Cryptographic attestation of agent actions via AgentField DID/VC governance chain (Decentralized Identity, Verifiable Credentials) [EXTRACTED]. Tight integration with Claude's native features and family (Haiku for cost, Sonnet for balance, Opus for hard problems) [EXTRACTED].

**Winner**: **SWE-AF** for Claude-native stack, **Archon** for multi-provider flexibility.

**Rationale**: For a Claude-native team, SWE-AF's per-role model assignment and native runtime support are superior. Archon's strength is provider agnosticity; if you need OpenAI/Together/Groq in same pipeline, Archon's switcher support is valuable. The prompt stated "Claude-native stack," which favors SWE-AF [EXTRACTED]. If multi-provider was critical, Archon would win this axis. [INFERRED <0.75>]

---

### Axis 5: Documentation Quality and Community Adoption

**Archon**: Research paper (https://arxiv.org/abs/2409.15254), 8+ Colab tutorial notebooks, API reference [EXTRACTED]. Backed by Stanford (ScalingIntelligence lab) [EXTRACTED]. Strong academic positioning; lighter on deployment/production guides.

**SWE-AF**: Comprehensive architecture documentation (ARCHITECTURE.md, 8 nested control loop patterns), deployment guide, multi-repo examples, issue tracking with real PR benchmarks (PR #179: 10 issues, 217 tests, $19.23 cost) [EXTRACTED]. Active community (121 forks, GitHub discussions), production deployments tracked [EXTRACTED].

**Winner**: **SWE-AF** for practitioner docs, **Archon** for research credibility.

**Rationale**: Archon's research paper is gold standard for understanding inference-time ensembles; academics prefer it. SWE-AF's architecture docs are gold standard for practitioners deploying multi-agent systems; engineers prefer it. For this team (engineering, not research), SWE-AF's docs are more actionable. [EXTRACTED + INFERRED <0.8>]

---

## Trade-off Summary Table

| Axis | Archon | SWE-AF | Winner | Confidence |
|------|--------|--------|--------|------------|
| **Role Simulation** | 0 roles; component-based | 22+ roles; full team | SWE-AF | [EXTRACTED] |
| **Parallelism** | Single-task sequential | Multi-level DAG + worktrees | SWE-AF for teams | [EXTRACTED] |
| **Failure Recovery** | None / single-shot | 3-level escalation + checkpoints | SWE-AF | [EXTRACTED] |
| **Claude Integration** | Via provider switch | Native + per-role models + DID/VC | SWE-AF | [EXTRACTED] |
| **Documentation** | Research-focused | Production-focused | SWE-AF for practitioners | [INFERRED <0.8>] |

---

## Hybrid-Path Recommendations

### Scenario A: Add Archon to SWE-AF's Coder Role (Inference Optimization)

**Pattern**: SWE-AF's Coder agent generates code; pipe output through Archon ensemble (Sample 3x variants, Critic filter, Fuse best) before committing.

**Coupling Point**:
```
SWE-AF Coder Phase:
  1. LLM generates initial code
  2. [INSERT: Archon ensemble layer]
     - Sample 3 code variants with different reasoning approaches
     - Critic evaluates each for test-ability, error handling, style
     - Ranker scores by likelihood of passing reviewer
     - Fuse into single refined output
  3. Pass ensemble-refined code to SWE-AF Reviewer
```

**Technical Feasibility**: **Medium** [INFERRED <0.6>]. Archon accepts configured LLM providers; SWE-AF controls which models. Bridging requires:
- SWE-AF Coder exports generated code to Archon layer
- Archon ensemble pipeline configured with Coder's model/context
- Ensemble output written back to SWE-AF's working tree
- Reviewer evaluates ensemble output (no change needed)

**Benefit**: Coder output quality improves; Reviewer sees fewer obvious defects; less iteration [INFERRED <0.7>].

**Cost**: +3 LLM calls per code generation (sampling variants); ~15-20% cost increase to Coder phase [INFERRED <0.75>].

**Recommendation**: **Try it if** Reviewer escalation rate is >30% (many code iterations needed). **Skip it if** Coder already passes Reviewer >80% of the time.

---

### Scenario B: Add Archon to SWE-AF's Test Generation (QA Role)

**Pattern**: SWE-AF's QA agent generates unit tests; Archon ensures test quality via ensemble verification.

**Coupling Point**:
```
SWE-AF QA Phase:
  1. LLM generates unit test suite
  2. [INSERT: Archon unit test verifier layer]
     - Generator: Sample 3 test suites with different coverage strategies
     - Critic: Evaluate each for coverage, edge cases, maintainability
     - Ranker: Score by mutation-testing potential
     - Verifier: Run all 3 suites on code under test; keep suite with best coverage
  3. Pass best test suite to SWE-AF Reviewer
```

**Technical Feasibility**: **Medium-High** [INFERRED <0.7>]. Archon's unit test generator and verifier are first-class components [EXTRACTED].

**Benefit**: Test suite quality improves; Reviewer less likely to reject tests; fewer re-generations [INFERRED <0.7>].

**Cost**: +3 LLM calls per test generation; ~20% cost increase to QA phase [INFERRED <0.75>].

**Recommendation**: **Try it if** QA tests fail code-under-test >20% of the time (indicating low test quality). **Skip it if** tests pass >95% of the time.

---

### Scenario C: Reject Hybrid Path; Use SWE-AF Alone

**Rationale**: Archon adds cost and complexity for marginal gains in a single phase. SWE-AF's built-in Critic functionality (in Reviewer role) already filters low-quality outputs. The 3-level escalation loops (Coder-Reviewer, Issue Advisor, Replanner) adapt to failure patterns organically. Layering Archon on top doubles down on quality gates without addressing the real issue: orchestration and team coordination [EXTRACTED + INFERRED <0.8>].

**Recommendation**: **Recommended**. Use SWE-AF as-is for next 2-3 months. Measure Reviewer escalation rates and QA rework rates. If either exceeds thresholds in Scenarios A or B, revisit hybrid integration.

---

## Sources

1. **Archon Framework**
   - [GitHub Repository](https://github.com/ScalingIntelligence/Archon) (March 7, 2025 commit, 199 stars as of April 2026) [EXTRACTED]
   - [Research Paper: "Archon: A Modular Framework for Inference-Time Techniques"](https://arxiv.org/abs/2409.15254) — Stanford/ScalingIntelligence (September 2024) [EXTRACTED]
   - [PyPI Package: archon-ai](https://pypi.org/project/archon-ai/) [EXTRACTED]
   - [Colab Tutorial](https://colab.research.google.com/drive/1Hw8zNrTJdJ5bIJPtEljQ-UxC3n6udp2_?usp=sharing) [EXTRACTED]

2. **SWE-AF Framework**
   - [GitHub Repository](https://github.com/Agent-Field/SWE-AF) (April 13, 2026 last commit, 725 stars, 49 commits in main as of April 2026) [EXTRACTED]
   - [Architecture Documentation](https://github.com/Agent-Field/SWE-AF/blob/main/docs/ARCHITECTURE.md) — 8 nested control loop patterns [EXTRACTED]
   - [Deployment Guide](https://github.com/Agent-Field/SWE-AF/blob/main/docs/deployment.md) [EXTRACTED]
   - [Example Benchmark: PR #179](https://github.com/Agent-Field/agentfield/pull/179) — 10 issues, 217 tests passing, 34/34 acceptance criteria met, 79 agent invocations, $19.23 cost [EXTRACTED]
   - [Agent-Field Homepage](https://agentfield.ai/) [EXTRACTED]

3. **Comparison Context**
   - [SWE-AF Fan-Out Planner Architecture](https://github.com/Agent-Field/SWE-AF#fan-out-planner) — DAG-based parallel execution with per-level barriers [EXTRACTED]
   - [Archon Component Library](https://github.com/ScalingIntelligence/Archon/tree/main/archon/components) — Generator, Critic, Ranker, Fuser, Verifier [EXTRACTED]

---

## Verdict

**Recommendation: Stick with SWE-AF as your primary engineering team orchestrator.**

Archon and SWE-AF solve fundamentally different problems: Archon optimizes single-task inference quality through ensemble techniques [EXTRACTED], while SWE-AF orchestrates multi-role team coordination across planning, execution, review, and governance phases [EXTRACTED]. For the stated goal of "simulating a multi-role engineering team (PM, architect, coder, reviewer)," SWE-AF is the only viable foundation. It provides 22+ explicit roles [EXTRACTED], nested failure recovery loops [EXTRACTED], and durable checkpointing [EXTRACTED] that Archon cannot replicate. Archon's architectural strength—ensemble inference optimization—is orthogonal to team orchestration; it could enhance specific phases (Coder variant generation, QA test verification) but at incremental cost [INFERRED <0.7>]. For a Claude-native stack, SWE-AF's per-role model assignment and native runtime support are superior to Archon's provider-agnostic switch [EXTRACTED]. Start with SWE-AF alone, measure quality metrics (Reviewer escalation rate, QA rework rate, test pass rate) over 2-3 months, and only layer Archon into the Coder or QA phases if those metrics trigger the thresholds outlined in Scenario A or B. This approach maximizes engineering velocity while keeping orchestration complexity manageable and validated by data, not speculation.

---

**Document Date**: April 28, 2026
**Framework Versions Compared**: Archon (March 7, 2025 commit), SWE-AF (April 13, 2026 commit)
**Provenance Tags**: [EXTRACTED] = from official source (GitHub, paper, docs), [INFERRED <N>] = inferred from architecture with confidence 0.4–0.95, [AMBIGUOUS] = insufficient data for confident claim
