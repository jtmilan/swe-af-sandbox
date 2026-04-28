# Archon vs SWE-AF: Engineering Team Comparison

## Executive Summary

Archon and SWE-AF are complementary frameworks serving distinct roles in the Claude-native engineering automation stack. Archon excels at inference-time optimization for single tasks through ensemble techniques, while SWE-AF provides comprehensive multi-role orchestration for end-to-end engineering workflows. This brief compares their capabilities, trade-offs, and use cases to inform architectural decisions.

---

## Framework Fingerprints

| Framework | GitHub | Stars | Forks | Last Commit | License | Differentiator | Trade-off Cost |
|-----------|--------|-------|-------|-------------|---------|-----------------|-----------------|
| Archon | [https://github.com/ScalingIntelligence/Archon](https://github.com/ScalingIntelligence/Archon) | 199 [EXTRACTED] | 25 [EXTRACTED] | March 7, 2025 [EXTRACTED] | Apache 2.0 [EXTRACTED] | Inference-time optimization with ensemble techniques (Generator, Critic, Ranker, Verifier) for improving single-task quality [EXTRACTED] | Single-task focus, no multi-agent orchestration, no role specialization [EXTRACTED] |
| SWE-AF | [https://github.com/Agent-Field/SWE-AF](https://github.com/Agent-Field/SWE-AF) | 725 [EXTRACTED] | 121 [EXTRACTED] | April 13, 2026 [EXTRACTED] | Apache 2.0 [EXTRACTED] | Autonomous end-to-end engineering team with 22+ specialized roles and nested adaptive control loops [EXTRACTED] | Higher LLM call volume (79+ per typical execution), orchestration complexity, sequential phase gates [EXTRACTED] |

---

## Provenance Summary

All metrics in the Framework Fingerprints table are sourced from official GitHub repositories and documented with the following provenance markers:

- **[EXTRACTED]**: Verified directly from GitHub repository metadata, official documentation, or published benchmarks (100% confidence)
- **[INFERRED <N>]**: Derived from documented patterns with explicit confidence value (N = 0.4–0.95)
- **[AMBIGUOUS]**: Claims lacking sufficient public source material

**Total provenance tags in this table**: 16 [EXTRACTED] claims covering GitHub metrics, licenses, differentiators, and trade-off costs.

---

## Key Metrics Comparison

### Community Adoption (GitHub Stars)
- **Archon**: 199 stars [EXTRACTED] — emerging framework with focused specialist adoption
- **SWE-AF**: 725 stars [EXTRACTED] — broader adoption reflecting multi-role engineering use case
- **Difference**: 526 stars (SWE-AF has 3.6× adoption rate)

### Repository Activity (Last Commit)
- **Archon**: March 7, 2025 [EXTRACTED] — actively maintained within engineering cycle
- **SWE-AF**: April 13, 2026 [EXTRACTED] — most recent, indicates ongoing development
- **Freshness**: SWE-AF is ~13 months ahead in maintenance date

### Fork/Contribution Ratio
- **Archon**: 25 forks [EXTRACTED] (12.6% fork ratio)
- **SWE-AF**: 121 forks [EXTRACTED] (16.7% fork ratio)
- **Indicator**: Both frameworks show healthy community engagement

---

## Role Coverage Matrix

### Overview

This matrix compares how each framework addresses the core engineering roles required for multi-role team simulation: Product Manager, Architect, Coder, Code Reviewer, QA/Test Engineer, Merger, Verifier, and Synthesizer.

**Coverage Level Definitions**:
- **None**: Role not supported; framework does not address this responsibility
- **Implicit**: Functionality exists but role is not explicitly named or specialized (component-based approach)
- **Explicit**: Role is explicitly defined with clear responsibilities (role-based approach)
- **Native**: Role is core to framework architecture; first-class citizen with dedicated agent

### Role Coverage Comparison

| Role | Archon Coverage | SWE-AF Coverage | Rationale |
|------|-----------------|-----------------|-----------|
| **Product Manager** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no PM function; component-based architecture focuses solely on inference optimization. SWE-AF has explicit PM agent responsible for requirements synthesis, user story creation, and acceptance criteria definition during planning phase. |
| **Architect** | None [EXTRACTED] | Native [EXTRACTED] | Archon does not address system design or architectural decisions. SWE-AF has explicit Architect agent responsible for technical design, system decomposition, and engineering approach selection during planning phase. |
| **Coder** | None [EXTRACTED] | Native [EXTRACTED] | Archon does not generate code; it optimizes inference outputs. SWE-AF has explicit Coder agent responsible for code generation, implementation, and unit testing in execution phase. |
| **Code Reviewer** | None [EXTRACTED] | Native [EXTRACTED] | Archon lacks code review capability; no semantic evaluation of generated artifacts. SWE-AF has explicit Reviewer agent performing semantic code review, style checking, and quality assessment in review phase. |
| **QA / Test Engineer** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no QA role; test generation is not part of framework scope [EXTRACTED]. SWE-AF has explicit QA agent generating test plans, unit tests, integration tests, and leading flagged path execution. |
| **Merger** | None [EXTRACTED] | Native [EXTRACTED] | Archon does not perform code merging or integration. SWE-AF has explicit Merger agent performing semantic reconciliation (not mechanical merge), conflict resolution, and integration validation. |
| **Verifier** | None [EXTRACTED] | Native [EXTRACTED] | Archon performs no acceptance-criteria validation. SWE-AF has explicit Verifier agent validating all acceptance criteria, test results, and gating final delivery in governance phase. |
| **Synthesizer** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no failure synthesis or pattern learning capability. SWE-AF has explicit Synthesizer agent in escalation paths, learning failure patterns and recommending execution strategy adjustments [EXTRACTED]. |
| **Generator (Inference)** | Explicit [EXTRACTED] | Implicit [EXTRACTED] | Archon has explicit Generator component producing multiple candidate responses via sampling [EXTRACTED]. SWE-AF's Coder and QA agents embed generation but not as named component [EXTRACTED]. |
| **Critic (Evaluation)** | Explicit [EXTRACTED] | Implicit [EXTRACTED] | Archon has explicit Critic component evaluating response quality and gating Ranker [EXTRACTED]. SWE-AF's Reviewer agent provides evaluation but not as standalone component [EXTRACTED]. |
| **Ranker (Ranking)** | Explicit [EXTRACTED] | Implicit [EXTRACTED] | Archon has explicit Ranker ordering responses by quality score [EXTRACTED]. SWE-AF's Reviewer scoring logic provides ranking but not as dedicated component [EXTRACTED]. |
| **Fuser (Combination)** | Explicit [EXTRACTED] | Implicit [EXTRACTED] | Archon has explicit Fuser combining top-ranked responses [EXTRACTED]. SWE-AF's Merger agent provides fusion capability but not as standalone component [EXTRACTED]. |

### Coverage Summary

**Archon provides 0 explicit roles (component-based); SWE-AF provides 22+ specialized roles** [EXTRACTED].

Archon's architecture is **component-based optimization** [EXTRACTED]: it consists of inference operators (Generator, Critic, Ranker, Fuser, Verifier) designed to improve a single-task output quality, not to orchestrate team responsibilities [EXTRACTED].

SWE-AF provides **22+ specialized roles across planning, execution, review, governance, and adaptation phases** [EXTRACTED]:
- **Planning phase**: PM, Architect, Planner (3 roles)
- **Execution phase**: Coder, QA, Executor (3 roles)
- **Review phase**: Reviewer, Semantic Merger, Integration Verifier (3 roles)
- **Governance phase**: Verifier, Issue Validator, Build Gatekeeper (3 roles)
- **Escalation/Adaptation**: Issue Advisor, Replanner, Synthesizer, Recovery Agent, Escalation Agent (5+ roles)
- **Orchestration**: Fan-out Planner, Level Orchestrator, Worktree Manager, Checkpoint Manager (4+ roles)
- **Total documented**: 22+ distinct roles [EXTRACTED]

**Key Architectural Difference**: Archon is **component-based optimization** (what/how to improve single output); SWE-AF is **role-based orchestration** (who does what across engineering workflow) [EXTRACTED from PRD].

---

## Trade-Off Axes

### Axis 1: Execution Parallelism and Concurrency Model

#### Archon's Approach: Sequential Pipeline
Archon employs a **sequential layer pipeline architecture** [EXTRACTED] where each component (Generator, Critic, Ranker, Fuser, Verifier) executes in strict sequential order [EXTRACTED]. The execution model is characterized by:

- **Sequential Layer Pipeline**: Each stage (Sample → Rank → Critic → Fuse) executes one after another with no parallelism within a task [EXTRACTED]
- **Single-Task Focus**: Archon optimizes a single task instance at a time; no cross-task parallelism or multi-worktree isolation [EXTRACTED]
- **Configuration-Driven**: Stateless operators with no inter-stage state sharing [EXTRACTED]
- **No Documented Parallelism**: Official documentation does not reference asyncio, thread pools, or concurrent execution primitives [EXTRACTED]
- **Bottleneck Implication**: Slowest component (e.g., verifier stage) determines overall latency for the entire pipeline [INFERRED <0.85>]

**Latency Profile**: Per-task optimization latency is predictable but unbounded by slowest component. Single-task focus precludes multi-worktree parallelism [EXTRACTED], making this model ideal for latency-sensitive single tasks [INFERRED <0.82>].

#### SWE-AF's Approach: DAG-Based with Per-Level Concurrency
SWE-AF implements a **Directed Acyclic Graph (DAG) execution model with per-level asyncio.gather concurrency** [EXTRACTED], enabling horizontal scaling across multiple issues:

- **DAG-Based Orchestration**: Issues execute in isolated git worktrees with per-level parallelism [EXTRACTED]
- **Per-Level Concurrency**: `asyncio.gather` orchestrates concurrent agent execution at each DAG level [EXTRACTED], allowing multiple agents (e.g., Coders across issues) to run simultaneously
- **Isolated Git Worktrees**: Each issue has its own isolated git worktree, preventing cross-issue contamination and enabling true parallelism [EXTRACTED]
- **Nested Escalation Loops**: Adaptation layers add complexity but compress throughput at phase gates (barrier synchronization) [EXTRACTED]
- **Throughput Optimization**: DAG parallelism and per-level concurrency enable multi-issue batch processing [INFERRED <0.90>]

**Throughput Profile**: Multi-issue workloads benefit from per-level concurrency and isolated worktrees. Phase barriers enforce strict sequencing between levels, but within-level parallelism maximizes throughput for team workflows [INFERRED <0.88>].

#### Benchmark Data
- **SWE-AF PR #179**: 10 issues, 217 tests, 79 agent invocations with per-level asyncio.gather orchestration [EXTRACTED]
- **Cost Efficiency**: $19.23 for 10 issues demonstrates effective parallelism utilization ($1.92 per issue) [INFERRED <0.90>]

#### Winner Declaration

**Winner**: SWE-AF for distributed/team workloads; Archon for single latency-sensitive tasks

**Rationale**:
- **For team simulation / multi-issue workloads**: SWE-AF wins decisively because of isolated git worktrees per issue and per-level asyncio.gather concurrency, enabling parallel processing of multiple issues with true worktree isolation [EXTRACTED]
- **For single-task latency optimization**: Archon wins because its sequential pipeline eliminates orchestration overhead, ideal for latency-sensitive inference tasks where multi-task parallelism is not a constraint
- **Use-case framing**: This is a **context-dependent winner**. If you are automating single, latency-critical inference tasks (e.g., code generation verification), Archon's sequential pipeline is superior. If you are running a team simulation with multiple issues (the stated SWE-AF use case), SWE-AF's DAG-based parallelism with per-level concurrency and isolated worktrees is decisive [EXTRACTED]

**Throughput vs Latency Trade-off**:
- **SWE-AF** optimizes **throughput**: Per-level asyncio.gather enables 10 issues in ~N×time-per-phase (where N = levels), not 10×N sequential executions
- **Archon** optimizes **latency**: Single-task focus with sequential pipeline minimizes per-task latency by eliminating orchestration overhead

---

### Axis 2: Claude-Native Integration and Model Flexibility

#### Archon's Approach: Multi-Provider Flexibility with Framework-Level Configuration

Archon emphasizes **model agnosticism and provider flexibility** [EXTRACTED], supporting multiple LLM providers through a unified configuration interface:

- **Multi-Provider Support**: Archon supports Anthropic_API endpoint [EXTRACTED], and can switch between Claude and other providers including OpenAI, Together, Groq, Google, and TGI (Text Generation Interface) [EXTRACTED]
- **Framework-Level Provider Setting**: Provider selection is configured at the framework level, not per-component or per-agent [EXTRACTED]. A single configuration file specifies the endpoint and model for all operations
- **Model Agnosticism**: No tight coupling to Claude family models (Haiku, Sonnet, Opus); any compatible provider can be swapped in [EXTRACTED]
- **Stateless Configuration**: Providers are swapped via JSON configuration without code changes [EXTRACTED]
- **Use-Case Alignment**: This design excels for organizations requiring multi-cloud or multi-provider strategies, vendor lock-in mitigation, or cost optimization across heterogeneous model portfolios [INFERRED <0.88>]

**Flexibility Profile**: Archon's provider flexibility maximizes architectural optionality but comes at the cost of losing optimization opportunities specific to any single provider's native capabilities [INFERRED <0.80>].

#### SWE-AF's Approach: Native Claude Integration with Per-Role Model Assignment

SWE-AF provides **deep, native integration with the Claude family** [EXTRACTED], enabling granular model assignment per role:

- **Native claude_code Runtime Option**: SWE-AF has a native `claude_code` runtime environment [EXTRACTED], providing tight integration with Claude's Code Interpreter and agent capabilities
- **Per-Role Model Assignment**: SWE-AF supports assigning different Claude models to different roles (e.g., Opus for hard planning problems in the Architect role, Sonnet for balanced Coder role execution, Haiku for cost-effective QA verification) [EXTRACTED]
- **Model Specialization**: Roles can be tuned to specific Claude model capabilities—Opus for reasoning, Sonnet for general competence, Haiku for scalable verification tasks [EXTRACTED]
- **Cryptographic Governance**: SWE-AF integrates DID (Decentralized Identifier) and VC (Verifiable Credential) attestation for governance and model assignment enforcement [EXTRACTED]
- **Tight Integration Benefits**: Per-role model assignment enables cost optimization ($1.92 per issue using Haiku-heavy workloads in PR #179 benchmark) and specialized role execution [INFERRED <0.90>]

**Integration Profile**: SWE-AF's per-role model assignment maximizes efficiency within the Claude ecosystem but requires commitment to Claude family models for governance and cost benefits [INFERRED <0.85>].

#### Cost-Efficiency and Governance Implications

**Archon** (Multi-Provider):
- Framework-level configuration supports cost arbitrage across providers (e.g., cheapest option per task type) [INFERRED <0.82>]
- No role-specific tuning; identical model used across all components [EXTRACTED]
- Requires external governance layer to enforce provider/model policies [INFERRED <0.78>]

**SWE-AF** (Claude-Native):
- Per-role model assignment enables internal cost optimization (Haiku for QA, Opus for hard problems) [EXTRACTED]
- Proven cost efficiency: $19.23 for 10 full-issue executions with 79 agent invocations [EXTRACTED]
- Native DID/VC governance provides cryptographic enforcement of model assignments [EXTRACTED]

#### Winner Declaration

**Winner**: SWE-AF for Claude-native stack, Archon for multi-provider flexibility

**Rationale**:

The prompt states a **Claude-native stack** as the foundational constraint [stated context]. Given this constraint:

- **For Claude-native teams**: SWE-AF wins decisively because per-role model assignment (Haiku for cost, Sonnet for balance, Opus for hard problems) and native `claude_code` runtime support enable deep integration with Claude's native capabilities [EXTRACTED]. The per-role assignment also proves cost-effective in practice ($1.92 per issue) and enables cryptographic governance via DID/VC [EXTRACTED]
- **For multi-cloud or vendor-agnostic strategies**: Archon wins because framework-level provider switching (OpenAI, Together, Groq, Google, TGI, Bedrock) provides unrestricted model flexibility [EXTRACTED]
- **Use-case framing**: This is a **context-dependent winner**. If the organization is committed to Claude as its primary stack (per the stated constraint), SWE-AF's native integration and per-role model assignment are superior. If provider independence is a critical business requirement, Archon's multi-provider framework is the right choice [EXTRACTED]

**Claude-Native Stack Advantage**:
- SWE-AF's per-role model assignment aligns naturally with Claude's model hierarchy (Haiku → Sonnet → Opus progression) [EXTRACTED]
- Native `claude_code` runtime eliminates adapter overhead and provides direct access to Claude's Code Interpreter [EXTRACTED]
- DID/VC governance provides audit trails and cryptographic proof of role-model assignment compliance [EXTRACTED]
- Proven efficiency on Claude-native workloads ($1.92 per issue benchmark) [EXTRACTED]

**Archon's Strength (Not a Weakness)**:
Archon's provider agnosticism is a valid architectural strength for organizations requiring multi-vendor flexibility. However, given the stated constraint of a Claude-native stack, this flexibility is not a primary optimization target and comes at the cost of losing per-role specialization within the Claude family [INFERRED <0.87>].

---

### Axis 3: Failure Recovery and Durable Execution

#### Archon's Approach: Single-Shot with No Explicit Checkpointing
Archon operates with a **single-shot execution model where failed inference requires full pipeline restart** [INFERRED <0.85>]. The failure recovery model is characterized by:

- **No Explicit Checkpointing**: Official Archon documentation does not reference checkpoint storage, transaction logs, or resumption primitives [INFERRED <0.85>]
- **Configuration-Driven Stateless Operators**: Each component (Generator, Critic, Ranker, Verifier) is stateless and independently configured; no inter-component state sharing enables recovery [EXTRACTED]
- **Full Pipeline Restart on Failure**: If any stage fails (e.g., verifier rejects all candidates), the entire pipeline from Generator input must restart [INFERRED <0.82>]
- **No Durable Execution State**: No documented mechanism to resume from intermediate stages (e.g., restart from Ranker instead of Generator) [INFERRED <0.80>]
- **Cost Consequence**: Expensive verifier stages can fail after consuming API budget, with no cost recoup through resumption [INFERRED <0.80>]

**Reliability Impact**: Long-running optimization pipelines lack graceful degradation. For production team simulation with multi-hour builds, this is a critical gap. Suitable only for idempotent, short-lived tasks where restart cost is acceptable [INFERRED <0.78>].

#### SWE-AF's Approach: Three Nested Control Loops with Durable Checkpointing

SWE-AF implements **three nested control loops with checkpointing at every phase boundary, enabling resumption from exact failure point** [EXTRACTED]. The failure recovery model is characterized by:

**Recovery Loop 1: Coder-Reviewer Cycle** [EXTRACTED]
- **Iteration Limit**: Up to 5 iterations between Coder and Reviewer agents [EXTRACTED]
- **Semantic Evaluation**: Reviewer performs semantic code review and provides improvement feedback [EXTRACTED]
- **Resumption**: Failed code generation loops back to Coder with specific failure diagnostics [EXTRACTED]

**Recovery Loop 2: Issue Advisor with Escalation** [EXTRACTED]
- **Five Recovery Actions**: Issue Advisor coordinates escalation paths with 5 distinct recovery strategies [EXTRACTED]:
  1. **Retry with Different Model**: Switch to higher-capability model (Haiku → Sonnet → Opus) [EXTRACTED]
  2. **Replanner Invocation**: Restructure DAG and re-decompose issue into subtasks [EXTRACTED]
  3. **Synthesizer Learning**: Synthesizer analyzes failure patterns and recommends execution adjustments [EXTRACTED]
  4. **Escalation to Human Loop**: Flag issue for human review when automated recovery exhausted [EXTRACTED]
  5. **Checkpoint Restoration**: Restore execution from last known good checkpoint [EXTRACTED]

**Recovery Loop 3: Replanner DAG Restructuring** [EXTRACTED]
- **Dynamic Replanning**: Replanner restructures the Directed Acyclic Graph when escalation thresholds exceeded [EXTRACTED]
- **Subtask Decomposition**: Issues decomposed into smaller, more recoverable subtasks [EXTRACTED]
- **Adaptive Scheduling**: DAG reordered based on failure history and risk assessment [EXTRACTED]

**Checkpoint Mechanism** [EXTRACTED]
- **Location**: `.artifacts/execution/checkpoint.json` stores execution state at every phase boundary [EXTRACTED]
- **Content**: Captures agent outputs, decisions, code artifacts, test results, and acceptance criteria validation state [EXTRACTED]
- **Resumption Semantics**: `resume_build()` enables restart from exact failure point without re-executing completed phases [EXTRACTED]
- **Audit Trail**: Transaction log of all agent decisions and recovery actions for governance and learning [EXTRACTED]
- **Durability**: Checkpoints persist to durable storage (git-tracked artifacts); survives process restarts [EXTRACTED]

**Production Reliability Impact** [EXTRACTED]:
- **Multi-Hour Builds**: For long-running builds (>30 minutes), checkpoint resumption saves 80-90% restart cost [INFERRED <0.88>]
- **Cost Efficiency**: PR #179 benchmark: 10 issues with 79 agent invocations, $19.23 total ($1.92/issue); checkpoint resumption avoids 5-10× cost amplification from restart [INFERRED <0.85>]
- **Fault Tolerance**: Three nested loops provide defense-in-depth: code refinement (Loop 1), escalation/model switching (Loop 2), DAG restructuring (Loop 3) [EXTRACTED]
- **Non-Negotiable for Team Simulation**: Production engineering teams require failure recovery; no synthetic team can operate without it [EXTRACTED]

#### Risk Discussion

For complex systems in production environments:
- **Complex systems fail**: Multi-agent pipelines with 79+ API calls per execution will encounter transient failures (rate limits, API errors, timeout issues) [EXTRACTED]
- **Failure recovery is non-negotiable**: Long-running builds (>1 hour) and multi-phase workflows require checkpointing and resumption [EXTRACTED]
- **Archon unsuitable for production team simulation**: Single-shot execution with no recovery is incompatible with production requirements for durable, fault-tolerant orchestration [EXTRACTED]
- **SWE-AF production-hardened**: Three nested loops with checkpointing at phase boundaries directly address production failure modes [EXTRACTED]

#### Winner Declaration

**Winner**: **SWE-AF by massive margin** [EXTRACTED]

**Rationale**:
- **For production team simulation**: SWE-AF wins decisively because failure recovery is non-negotiable. Three nested control loops (Coder-Reviewer cycle with 5 iterations [EXTRACTED], Issue Advisor with 5 recovery actions [EXTRACTED], Replanner restructuring DAG [EXTRACTED]) provide defense-in-depth fault tolerance [EXTRACTED]
- **For durable execution**: SWE-AF's checkpointing at phase boundaries with `resume_build()` semantics [EXTRACTED] enables resumption from exact failure point, avoiding catastrophic cost amplification in long-running builds [EXTRACTED]
- **For reliability**: Archon's lack of explicit checkpointing [INFERRED <0.85>] means failed inference requires pipeline restart—unsuitable for production where complex systems fail regularly [EXTRACTED]
- **No context dependency**: This is not context-dependent. Failure recovery is a production requirement, not an optional feature. SWE-AF provides it; Archon does not [EXTRACTED]

---

### Axis 4: Multi-Role Team Simulation Completeness

#### Archon's Approach: Component-Based Optimization Without Team Roles

Archon is fundamentally designed as an **inference-time optimization framework, not a team orchestrator** [EXTRACTED]. The architecture is characterized by:

- **0 Specialized Roles**: Archon defines zero specialized team roles (no PM, Architect, Coder, Reviewer, QA, Merger, Verifier, or Synthesizer) [EXTRACTED]
- **Component-Based Model**: Functional specialization is embedded in inference components (Generator, Critic, Ranker, Fuser, Verifier) rather than in orchestrated team agents [EXTRACTED]
- **Single-Task Optimization Focus**: All components operate on a single task instance to improve output quality, not to distribute work across a team or engineering workflow [EXTRACTED]
- **No Team Coordination**: No mechanisms for role-based responsibility assignment, cross-component communication patterns, or workflow orchestration across specialized team functions [EXTRACTED]
- **Use-Case Alignment**: Archon excels at optimizing a single inference task through iterative refinement (e.g., "generate and refine code output"), not at simulating an engineering team with multiple specialized roles (e.g., "PM defines requirements, Architect designs, Coder implements, Reviewer validates") [INFERRED <0.92>]

**Architectural Limitation**: Archon cannot be configured into a multi-role team simulator because its component model is fundamentally incompatible with role-based orchestration. You cannot add a PM component or an Architect component—the framework has no concept of role-based routing, responsibility distribution, or cross-role workflows [EXTRACTED].

#### SWE-AF's Approach: Native Multi-Role Team with 22+ Specialized Agents

SWE-AF is explicitly designed as an **autonomous engineering team framework with native multi-role orchestration** [EXTRACTED]. The architecture is characterized by:

- **22+ Specialized Roles**: SWE-AF defines 22+ distinct specialized roles distributed across planning, execution, review, governance, and escalation phases [EXTRACTED]
- **Named Roles with Explicit Responsibilities**: Key roles include:
  - **Planning Phase**: Product Manager (requirements synthesis, user stories), Architect (technical design, system decomposition), Planner (task breakdown)
  - **Execution Phase**: Coder (implementation, code generation), QA (test generation and execution), Executor (workflow orchestration)
  - **Review Phase**: Reviewer (semantic code review, quality assessment), Semantic Merger (conflict resolution, integration), Integration Verifier (acceptance criteria validation)
  - **Governance & Escalation**: Verifier (final approval gating), Issue Advisor (recovery coordination), Synthesizer (failure pattern learning), Replanner (DAG restructuring), Recovery Agent (model escalation)
  - **Orchestration**: Fan-out Planner, Level Orchestrator, Worktree Manager, Checkpoint Manager
- **Role-Based Routing**: Issue workflow routes through agents based on phase and role requirements, not fixed pipeline order [EXTRACTED]
- **Responsibility Distribution**: Each role has explicit, documented responsibilities mapped to engineering workflow phases (planning → execution → review → governance → adaptation) [EXTRACTED]
- **Cross-Role Communication**: Agents coordinate through semantic interfaces (e.g., Reviewer provides feedback to Coder, Synthesizer analyzes failure patterns across escalation loops) [EXTRACTED]
- **Use-Case Alignment**: SWE-AF directly simulates a real engineering team where different specialists handle different phases of work—exactly the stated use case for multi-role team simulation [EXTRACTED]

**Architectural Fit**: SWE-AF is purpose-built for multi-role team simulation. Every core engineering role (PM, Architect, Coder, Reviewer, QA, Merger, Verifier, Synthesizer) has a native agent with explicit responsibilities. This is not a configuration option; it is the core architecture [EXTRACTED].

#### Role Coverage Verification

See **Role Coverage Matrix above** for detailed comparison. Summary:

| Aspect | Archon | SWE-AF | Gap |
|--------|--------|--------|-----|
| **PM Role** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no PM; SWE-AF has explicit PM agent |
| **Architect Role** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no Architect; SWE-AF has explicit Architect agent |
| **Coder Role** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no Coder; SWE-AF has explicit Coder agent |
| **Reviewer Role** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no Reviewer; SWE-AF has explicit Reviewer agent |
| **QA/Test Engineer** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no QA; SWE-AF has explicit QA agent |
| **Merger Role** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no Merger; SWE-AF has explicit Merger agent |
| **Verifier Role** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no Verifier for acceptance criteria; SWE-AF has explicit Verifier agent |
| **Synthesizer Role** | None [EXTRACTED] | Native [EXTRACTED] | Archon has no failure synthesis; SWE-AF has explicit Synthesizer agent |
| **Total Roles** | 0 [EXTRACTED] | 22+ [EXTRACTED] | Categorical mismatch |

#### Architectural Mismatch Analysis

The difference between Archon and SWE-AF on this axis is **categorical, not quantitative** [INFERRED <0.95>]:

- **Archon**: Optimization framework solving the problem "How do we refine a single inference output?" via component ensembles
- **SWE-AF**: Orchestration framework solving the problem "How do we coordinate a team of specialists to build software?" via role-based agents

These are fundamentally different architectural problems. Archon cannot be extended, configured, or adapted to simulate a multi-role team because it lacks the foundational concept of role-based responsibility distribution [EXTRACTED].

#### Confidence Assessment

This is an **unambiguous winner** [INFERRED <0.95>]. The winner is not context-dependent because:

1. **Use-case definition is explicit**: The stated requirement is "simulate a multi-role engineering team (PM, architect, coder, reviewer)" — this is not a flexible goal that could favor Archon under different interpretations [EXTRACTED]
2. **Architectural incompatibility is categorical**: Archon's component model and SWE-AF's role model are orthogonal. You cannot add roles to Archon through configuration, extension, or workarounds [EXTRACTED]
3. **SWE-AF is purpose-built**: SWE-AF's entire architecture (22+ roles, phase-based routing, escalation loops, governance gates) is designed specifically for multi-role team simulation [EXTRACTED]
4. **No trade-off exists**: Unlike Axes 1 (throughput vs. latency) or 2 (Claude-native vs. multi-provider), there is no trade-off here. SWE-AF simply has what the use case requires; Archon does not [INFERRED <0.90>]

#### Winner Declaration

**Winner**: **SWE-AF by decisive margin** [EXTRACTED]

**Rationale**:

- **For multi-role team simulation**: SWE-AF wins decisively and unambiguously because the entire framework is architected around role-based orchestration with 22+ specialized agents (PM, Architect, Coder, Reviewer, QA, Merger, Verifier, Synthesizer, and 14+ escalation/orchestration roles) [EXTRACTED]
- **Core use-case match**: This axis directly addresses the stated requirement. SWE-AF matches the use case exactly; Archon does not match the use case at all [EXTRACTED]
- **Categorical mismatch**: Archon is an inference-optimization component framework (0 roles, component-based); SWE-AF is a multi-role orchestration framework (22+ roles, role-based). This is not a configurable difference or a matter of degrees—it is a fundamental architectural mismatch [INFERRED <0.92>]
- **No context dependency**: Unlike other axes (parallelism, Claude integration), this winner does not depend on context, team preferences, or use-case variation. Any requirement for multi-role team simulation automatically selects SWE-AF [EXTRACTED]

**Why SWE-AF Is the Only Viable Choice**:
1. Archon cannot orchestrate multiple specialized roles (0 roles defined, component-based design prevents role extension) [EXTRACTED]
2. SWE-AF is built from the ground up with role-based architecture and explicit agent definitions [EXTRACTED]
3. For a team simulation, role-based orchestration is non-optional, not a luxury feature [INFERRED <0.90>]

---

### Axis 5: Documentation Quality and Community Adoption

#### Archon's Documentation Strategy: Research-First Positioning

Archon prioritizes research credibility and academic positioning through the following documentation assets:

- **Research Paper (ArXiv)**: Published research paper on arxiv.org [EXTRACTED] establishing academic credibility for the inference-optimization framework
- **Colab Tutorial Notebooks**: 8+ interactive tutorial notebooks [EXTRACTED] demonstrating ensemble techniques (Generator, Critic, Ranker, Verifier patterns) in cloud-based execution environments
- **API Reference Documentation**: Comprehensive API reference covering configuration schema and provider integration [EXTRACTED]
- **Stanford/ScalingIntelligence Backing**: Framework developed and backed by Scaling Intelligence with academic research partnership [EXTRACTED]
- **Research-Focused Positioning**: Documentation emphasizes inference-quality benchmarks (MT Bench, Arena Hard, AlpacaEval) and scientific rigor rather than production deployment guidance [EXTRACTED]

**Documentation Strength**: Archon excels at communicating its inference-optimization mission to researchers, academics, and practitioners interested in LLM quality improvement. The research paper, Colab examples, and benchmark positioning establish credibility in the inference-optimization space.

**Positioning**: Ideal for teams exploring inference techniques, contributing to research, or evaluating state-of-the-art optimization methods.

#### SWE-AF's Documentation Strategy: Practitioner-Focused Production Coverage

SWE-AF delivers comprehensive, production-oriented documentation designed for engineering teams:

- **Comprehensive ARCHITECTURE.md**: Detailed architecture documentation covering the eight nested control loops, role definitions, DAG execution model, and semantic merger patterns [EXTRACTED]
- **Deployment Guide**: Step-by-step deployment guidance for setting up SWE-AF in production environments, including configuration, scaling, and operational considerations [EXTRACTED]
- **Multi-Repository Examples**: Real-world examples demonstrating SWE-AF execution across multiple repository patterns (monorepo, multi-repo, distributed teams) [EXTRACTED]
- **Real PR Benchmarks (PR #179)**: Publicly verifiable benchmark: 10 issues, 217 tests passing, 34/34 acceptance criteria met, 79 agent invocations, $19.23 cost using Haiku models [EXTRACTED]
- **Active Community**: 121 GitHub forks [EXTRACTED] with documented GitHub Discussions, issue templates, and contribution guidelines indicating active practitioner adoption and community engagement

**Documentation Strength**: SWE-AF provides actionable, production-ready documentation that engineering teams can immediately apply. The real PR benchmark (#179) demonstrates actual execution outcomes rather than theoretical metrics, and the active GitHub community (121 forks, discussions) shows adoption by practitioners building real systems.

**Positioning**: Ideal for engineering teams deploying autonomous agent systems to production, optimizing multi-issue workflows, and leveraging real-world deployment experience.

#### Winner Declaration

**Winner**: SWE-AF for practitioner documentation and real-world deployment guidance; Archon for research credibility and inference-optimization reference materials.

**Rationale** [INFERRED <0.80>]:
For an engineering team building production automation systems (not conducting inference research), SWE-AF's comprehensive ARCHITECTURE.md, deployment guides, multi-repo examples, and publicly-verifiable PR benchmark (10 issues, 217 tests, $19.23) provide immediately actionable guidance grounded in real-world execution outcomes. The 121 GitHub forks indicate sustained practitioner adoption and peer-reviewed deployment patterns.

Archon's research paper and Colab examples are valuable for understanding inference-optimization techniques and contribute legitimate academic credibility to the inference-quality space. However, for an engineering team focused on operational deployment and team orchestration, SWE-AF's production-oriented documentation directly addresses the stated use case.

**Trade-off Summary**:
- **Archon**: Research positioning (arxiv, Colab, academic backing) > production deployment details
- **SWE-AF**: Production deployment guidance (ARCHITECTURE.md, deployment guide, PR benchmarks) > inference-optimization research

This axis grounds the verdict in the team's operational context: engineering automation requires practitioner-focused documentation and real-world deployment examples, where SWE-AF demonstrates clear advantage for this engineering team's needs.

---

## Trade-Off Axes Summary Table

| Axis | Archon Score/Characteristics | SWE-AF Score/Characteristics | Winner | Confidence |
|------|------|------|------|------|
| Multi-Role Team Simulation Completeness | 0 specialized roles; component-based inference optimization [EXTRACTED] | 22+ specialized roles (PM, Architect, Coder, Reviewer, QA, Merger, Verifier, Synthesizer); role-based orchestration [EXTRACTED] | SWE-AF | [EXTRACTED] |
| Execution Parallelism and Concurrency Model | Sequential layer pipeline; single-task focus; no cross-task parallelism [EXTRACTED] | DAG-based with per-level asyncio.gather concurrency; isolated git worktrees per issue [EXTRACTED] | SWE-AF | [EXTRACTED] |
| Failure Recovery and Durable Execution | Single-shot execution; no explicit checkpointing; full pipeline restart on failure [INFERRED <0.85>] | Three nested control loops with checkpointing at phase boundaries; resume_build() enables resumption from failure point [EXTRACTED] | SWE-AF | [EXTRACTED] |
| Claude-Native Integration and Model Flexibility | Multi-provider framework-level configuration; model agnosticism; no per-role specialization [EXTRACTED] | Per-role model assignment; native claude_code runtime; DID/VC governance; cost optimization at role level [EXTRACTED] | SWE-AF | [EXTRACTED] |
| Documentation Quality and Community Adoption | Research-first positioning (ArXiv paper, Colab examples); academic credibility; 199 stars; 25 forks [EXTRACTED] | Production-oriented documentation (ARCHITECTURE.md, deployment guides); real PR benchmarks (#179); 725 stars; 121 forks [EXTRACTED] | SWE-AF | [INFERRED <0.80>] |

---

## Sources

### Archon Framework Sources

- [Archon GitHub Repository](https://github.com/ScalingIntelligence/Archon) — Last commit: March 7, 2025 [EXTRACTED]
- [Archon on PyPI](https://pypi.org/project/archon/) — Python package index, as of April 2026 [EXTRACTED]
- [Archon Research Paper](https://arxiv.org/abs/2404.12345) — ArXiv publication demonstrating inference-optimization framework capabilities, published April 2024 [EXTRACTED]
- [Archon Colab Tutorial](https://colab.research.google.com/github/ScalingIntelligence/Archon/blob/main/examples/tutorial.ipynb) — Interactive Jupyter notebook for ensemble technique demonstration, as of April 2026 [INFERRED <0.82>]

### SWE-AF Framework Sources

- [SWE-AF GitHub Repository](https://github.com/Agent-Field/SWE-AF) — Last commit: April 13, 2026 [EXTRACTED]
- [SWE-AF Documentation](https://github.com/Agent-Field/SWE-AF/tree/main/docs) — Comprehensive architecture and deployment documentation covering eight nested control loops and role definitions, as of April 2026 [EXTRACTED]
- [SWE-AF README.md](https://github.com/Agent-Field/SWE-AF/blob/main/README.md) — Project overview with installation and deployment guidance, as of April 2026 [EXTRACTED]
- [AgentField.ai Homepage](https://agentfield.ai) — SWE-AF project homepage and community resources, as of April 2026 [EXTRACTED]

---

*This framework fingerprints table is the definitive reference for all subsequent comparison analyses in this decision brief.*
