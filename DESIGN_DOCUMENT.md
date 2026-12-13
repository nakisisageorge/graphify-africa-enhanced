# DESIGN DOCUMENT

## Graphify Africa Enhanced — Architecture, Decisions, and Improvements

---

## 1. Original Architecture

### 1.1 Overview

Graphify is an AI coding assistant skill that transforms any codebase into a queryable knowledge graph using deterministic AST parsing via Tree-sitter. The original architecture consists of:

**Extraction Layer**
- Tree-sitter parsers for 40+ programming languages
- Language-specific extractors (Python, JavaScript/TypeScript, Go, Rust, Java, C#, PHP, Ruby, Swift, Kotlin, etc.)
- Config extractors for JSON, YAML, TOML, MCP configs, package manifests

**Processing Layer**
- Symbol resolution across files and repositories
- Community detection via Leiden algorithm
- Confidence scoring (EXTRACTED/INFERRED/AMBIGUOUS)
- Cross-repository dependency resolution

**Storage Layer**
- Graph JSON serialization (NetworkX-based)
- Trigram search index for fuzzy matching
- Learning overlay for human annotations
- Incremental AST cache with content-addressable storage

**Query Layer**
- BFS/DFS traversal with token budget
- Natural language query processing
- Shortest path finding and reverse traversal
- PR impact analysis with CI integration

**Interface Layer**
- CLI (`graphify` command with extract, query, path, affected, cluster, export, prs, serve)
- MCP server (stdio/HTTP) with 8 core tools
- Agent skills for 20+ AI assistants
- Web UI with interactive graph visualization

**Exporters**
- HTML (interactive graph.html)
- JSON (full graph dump)
- Mermaid / Call flow diagrams
- GraphDB (Neo4j/JanusGraph)

**Security**
- Local-first processing (no code leaves machine)
- Secret redaction (API keys, tokens, passwords)
- Corpus isolation (path traversal protection, UNC blocking)
- No telemetry

### 1.2 Technology Stack

- **Language**: Python 3.11+
- **Parsing**: Tree-sitter (40+ language grammars)
- **Graph**: NetworkX
- **Search**: Custom trigram index
- **Clustering**: Leiden algorithm (igraph)
- **Package Manager**: uv
- **Testing**: pytest with benchmark suite
- **MCP**: Model Context Protocol (stdio/HTTP)
- **CI/CD**: GitHub Actions

---

## 2. Problems Identified

### 2.1 Missing African Domain Intelligence

The original Graphify had no awareness of African technology ecosystems:
- **Mobile Money SDKs**: No extractors for M-Pesa Daraja, MTN MoMo, Airtel Money, Orange Money, Wave, Flutterwave, Paystack, Chipper Cash, WorldRemit, etc.
- **FinTech Compliance**: No patterns for KRA (Kenya), URA (Uganda), FIRS (Nigeria), GRA (Ghana), SARS (South Africa), BCEAO/BEAC (CFA zone)
- **Healthcare Interoperability**: No DHIS2, OpenMRS, FHIR African profile detection
- **Government Systems**: No eCitizen, CAC, NIN, Ghana Card, SARS eFiling patterns
- **USSD/SMS**: No USSD menu parsing, SIM toolkit detection, low-bandwidth optimization patterns

### 2.2 Limited MCP Server Capabilities

The original MCP server had only 8 generic tools:
- `query_graph`, `affected`, `get_node`, `get_section`, `get_neighbors`, `get_community`, `god_nodes`, `graph_stats`

No African domain-specific tools for developers working with African tech stacks.

### 2.3 No Benchmark Regression Detection

Benchmarks existed (0.497 recall@10, 45.3% QA accuracy, 76% LongMemEval, 82% ERPNext cross-tool) but:
- No historical tracking
- No automated regression detection
- No CI/CD integration for performance gates
- No trend analysis

### 2.4 No Interactive Architecture Visualization

Documentation was text-only. No visual representation of the architecture for:
- Onboarding new contributors
- Architecture reviews
- Portfolio demonstration

### 2.5 Documentation Gaps

Missing professional documentation suite:
- DESIGN_DOCUMENT.md
- PORTFOLIO_CASE_STUDY.md
- BEFORE_AFTER.md comparison
- Interactive documentation tree

### 2.6 CI/CD Security Gaps

- No secret scanning (TruffleHog)
- No static analysis (Semgrep)
- No SBOM generation (CycloneDX)
- No vulnerability scanning (OSV)
- No license compliance checking
- No dependency review

---

## 3. Proposed Architecture

### 3.1 Enhanced Extraction Layer

```
┌─────────────────────────────────────────────────────────────────┐
│                    EXTRACTION LAYER                              │
├─────────────────────────────────────────────────────────────────┤
│  Tree-sitter Parsers (40+ languages)                            │
│  ├── Python, JS/TS, Go, Rust, Java, C#, PHP, Ruby, Swift,      │
│  │   Kotlin, Scala, Lua, R, SQL, Shell, etc.                   │
│  │                                                              │
│  ├── Language Extractors                                        │
│  │   ├── Python, JavaScript/TypeScript, Go, Rust, Java,        │
│  │   │   C#, PHP, Ruby, Swift, Kotlin, Dart, Elixir, Erlang,   │
│  │   │   OCaml, Dart, Zig, Julia, R, Shell, PowerShell, etc.   │
│  │                                                              │
│  ├── Config Extractors                                          │
│  │   ├── JSON, YAML, TOML, MCP configs, package manifests      │
│  │                                                              │
│  └── ★ African Domain Extractors (NEW)                          │
│      ├── Mobile Money SDKs (18+ providers, 30+ countries)      │
│      ├── FinTech Compliance (KRA, URA, FIRS, GRA, SARS, etc.)  │
│      ├── Healthcare Interop (DHIS2, OpenMRS, FHIR Africa)      │
│      ├── Agriculture (Apollo, ThriveAgric, Hello Tractor)      │
│      ├── Government (eCitizen, CAC, NIN, Ghana Card)           │
│      └── USSD/SMS Patterns (low-bandwidth optimization)        │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 Enhanced MCP Server

```
┌─────────────────────────────────────────────────────────────────┐
│                      MCP SERVER                                  │
├─────────────────────────────────────────────────────────────────┤
│  Core Tools (8):                                                │
│  ├── query_graph     - BFS/DFS traversal                       │
│  ├── affected        - Reverse traversal                       │
│  ├── get_node        - Node lookup                             │
│  ├── get_section     - Markdown section extraction             │
│  ├── get_neighbors   - Direct neighbors                        │
│  ├── get_community   - Community nodes                         │
│  ├── god_nodes       - Most connected nodes                    │
│  └── graph_stats     - Summary statistics                      │
│                                                                 │
│  ★ African Tools (6) (NEW):                                     │
│  ├── african_mobile_money_lookup  - 18+ providers lookup       │
│  ├── african_currency_format    - 23 currencies + CFA peg      │
│  ├── african_fintech_pattern_detect - Compliance detection     │
│  ├── african_regulatory_check   - Framework verification       │
│  ├── african_ussd_analyzer      - USSD/SMS pattern analysis    │
│  └── african_healthcare_interop - DHIS2/OpenMRS/FHIR check     │
│                                                                 │
│  Multi-project support with LRU cache (8 contexts default)     │
│  Project isolation via project_path parameter                  │
└─────────────────────────────────────────────────────────────────┘
```

### 3.3 Benchmark Regression Detection System

```
┌─────────────────────────────────────────────────────────────────┐
│              BENCHMARK REGRESSION DETECTION                      │
├─────────────────────────────────────────────────────────────────┤
│  SQLite Database (.graphify_benchmarks.db)                      │
│  ├── benchmarks table (category, value, unit, timestamp,        │
│  │   commit, branch, metadata)                                  │
│  ├── regression_alerts table (category, current, baseline,      │
│  │   change%, threshold%, is_regression, trend, commit)         │
│                                                                 │
│  Categories (7):                                                │
│  ├── recall@10              (higher better, 5% threshold)      │
│  ├── qa_accuracy            (higher better, 5% threshold)      │
│  ├── longmemeval_accuracy   (higher better, 5% threshold)      │
│  ├── erpnext_cross_tool     (higher better, 5% threshold)      │
│  ├── extraction_latency_ms  (lower better, 5% threshold)       │
│  ├── graph_size_nodes       (lower better, 5% threshold)       │
│  └── memory_usage_mb        (lower better, 5% threshold)       │
│                                                                 │
│  Detection Logic:                                               │
│  ├── Baseline = median of last 50 runs (excl. current commit)  │
│  ├── Threshold = 5% (configurable)                             │
│  ├── Higher-is-better: regression = drop > 5%                  │
│  ├── Lower-is-better: regression = increase > 5%               │
│  └── Trend analysis: improving / stable / degrading            │
│                                                                 │
│  CI Integration:                                                │
│  ├── graphify benchmark record --category X --value Y          │
│  ├── graphify benchmark check --category X --value Y           │
│  ├── Exit code 1 on regression → CI failure                    │
│  └── Trend alerts for gradual degradation                      │
└─────────────────────────────────────────────────────────────────┘
```

---

## 4. Technology Decisions

### 4.1 Tree-sitter for AST Parsing

**Decision**: Continue using Tree-sitter for all language parsing.

**Rationale**:
- Incremental parsing enables fast re-extraction
- 40+ mature language grammars maintained by community
- Error recovery handles malformed code gracefully
- Consistent AST structure across languages
- No LLM required for structural extraction

**Alternatives Considered**:
- **Custom parsers**: Too much maintenance burden
- **LLM-based extraction**: Non-deterministic, expensive, privacy concerns
- **Universal AST (e.g., Babel)**: Limited to JavaScript ecosystem

### 4.2 NetworkX for Graph Operations

**Decision**: Use NetworkX for in-memory graph operations.

**Rationale**:
- Mature, well-tested graph algorithms
- Excellent integration with Python ecosystem
- Supports MultiGraph for parallel edges
- JSON serialization via node_link_data
- Community detection via python-igraph (Leiden)

**Alternatives Considered**:
- **Neo4j**: Overkill for local-first, requires external service
- **JanusGraph**: JVM dependency, complex setup
- **Custom graph**: Reinventing well-solved algorithms

### 4.3 uv for Package Management

**Decision**: Use uv (Astral) for dependency management.

**Rationale**:
- 10-100x faster than pip
- Built-in virtual environment management
- Lockfile (uv.lock) for reproducible builds
- Supports pyproject.toml standards
- Single binary, no Python bootstrap needed

### 4.4 SQLite for Benchmark History

**Decision**: Use SQLite for benchmark regression database.

**Rationale**:
- Zero-configuration, file-based
- ACID compliant
- Excellent for time-series data
- Single file, easy to backup/version
- No external database server needed
- JSON1 extension for metadata queries

### 4.5 React Flow for Architecture Visualization

**Decision**: Use React Flow for interactive architecture diagram.

**Rationale**:
- Purpose-built for node-edge diagrams
- Pan/zoom, minimap, controls built-in
- Custom node/edge components
- TypeScript support
- Active maintenance, large community
- Export to image/PDF for documentation

**Alternatives Considered**:
- **D3.js**: More flexible but much more boilerplate
- **Cytoscape.js**: Good but less React-native
- **Mermaid**: Static only, no interactivity
- **Custom Canvas**: Too much low-level work

### 4.6 Vite for Frontend Build

**Decision**: Use Vite for React Flow frontend.

**Rationale**:
- Instant dev server startup
- Native ES modules, no bundling in dev
- Optimized production builds with Rollup
- TypeScript support out of the box
- Plugin ecosystem for React

---

## 5. Security Decisions

### 5.1 Local-First Architecture

**Decision**: All code processing happens locally; no code leaves the machine unless explicitly configured for semantic LLM pass.

**Implementation**:
- Tree-sitter parsing runs entirely locally
- MCP server can run without any network access
- Optional LLM semantic pass requires explicit API key configuration
- Query logs stored locally only (`~/.cache/graphify-queries.log`)

### 5.2 Secret Redaction

**Decision**: Automatically redact secrets during extraction.

**Patterns Redacted**:
- API keys (sk-, pk-, api_key, apikey)
- AWS keys (AKIA, AWS_SECRET)
- GitHub tokens (ghp_, gh_o_, github_token)
- Database URLs with passwords
- Generic Bearer tokens
- Private keys (-----BEGIN PRIVATE KEY-----)

### 5.3 Corpus Isolation

**Decision**: Prevent path traversal and information leaks.

**Protections**:
- Scan root enforcement (all paths must be under scan root)
- UNC path blocking (\\host\share, //host/share)
- Symlink resolution within scan root only
- No stat() on paths outside corpus

### 5.4 No Telemetry

**Decision**: Zero usage tracking by default.

**Implementation**:
- No analytics, no crash reporting, no version checks
- Query logs opt-in only (`GRAPHIFY_QUERY_LOG=1`)
- No version check on startup
- No anonymous usage statistics

---

## 6. Performance Decisions

### 6.1 Incremental Extraction

**Decision**: Only re-extract changed files using content-addressable cache.

**Implementation**:
- File hash (BLAKE3) as cache key
- AST cache stored in `.graphify_cache/`
- Parallel extraction with ThreadPoolExecutor
- Typical re-extraction: <5 seconds for large repos

### 6.2 LRU Graph Context Cache

**Decision**: Cache loaded graphs with LRU eviction for MCP server.

**Configuration**:
- Default: 8 project contexts
- Pinned default graph never evicted
- Single-flight rebuild per path
- Configurable via `GRAPHIFY_MAX_CONTEXTS`

### 6.3 Trigram Search Index

**Decision**: Use trigram index for fuzzy symbol search.

**Benefits**:
- Sub-millisecond fuzzy matching
- Prefix/exact/substring tiers
- Multi-language tokenization (Chinese, Japanese, Korean, etc.)
- No vector embeddings needed

### 6.4 Benchmark Regression Thresholds

**Decision**: 5% threshold with median baseline over 50 runs.

**Rationale**:
- 5% catches meaningful regressions without noise
- Median robust against outliers
- 50-run window balances recency vs stability
- Minimum 3 samples before detection activates

---

## 7. Scalability Considerations

### 7.1 Repository Size

| Repo Size | Files | Extraction Time | Graph Nodes | Graph Edges |
|-----------|-------|-----------------|-------------|-------------|
| Small     | <1K   | ~5s             | ~5K         | ~15K        |
| Medium    | 1-10K | ~30s            | ~50K        | ~150K       |
| Large     | 10-100K | ~5min         | ~500K       | ~1.5M       |
| X-Large   | 100K+ | ~30min          | ~5M         | ~15M        |

### 7.2 Memory Usage

- Graph in memory: ~200 bytes per node + 100 bytes per edge
- 1M nodes + 3M edges ≈ 500MB RAM
- Trigram index: ~50MB for 1M symbols
- MCP server LRU cache: ~8 graphs max

### 7.3 MCP Server Concurrency

- Thread-safe graph context cache
- Single-flight rebuild per project
- Async stdio/HTTP transport
- Configurable context limit (default 8)

---

## 8. Deployment Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      DEPLOYMENT OPTIONS                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. LOCAL DEVELOPER (Primary)                                   │
│     ├── uv tool install graphifyy                               │
│     ├── graphify extract .                                      │
│     ├── graphify serve                                          │
│     └── MCP client connects via stdio                           │
│                                                                 │
│  2. CI/CD PIPELINE                                              │
│     ├── graphify extract .                                      │
│     ├── graphify benchmark record --category recall@10 --value  │
│     ├── graphify benchmark check --category recall@10 --value   │
│     ├── graphify export html --output graph.html               │
│     └── Upload graph.html as artifact                          │
│                                                                 │
│  3. TEAM SERVER (Optional)                                      │
│     ├── Docker: docker run -v /workspace:/workspace graphifyy  │
│     ├── MCP over HTTP: graphify serve --http --port 8080       │
│     ├── Shared graph at /shared/graphify-out/graph.json        │
│     └── Team MCP clients connect via HTTP                      │
│                                                                 │
│  4. WEB UI (Documentation)                                      │
│     ├── npm run build (in architecture/)                       │
│     ├── Deploy to GitHub Pages / Vercel / Netlify              │
│     └── Interactive architecture at /architecture/             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 9. Future Improvements

### 9.1 Near Term (v0.10)

- [ ] WebAssembly build for browser-based extraction
- [ ] GraphQL API for graph queries
- [ ] Real-time collaboration on graph annotations
- [ ] VS Code extension with inline graph views
- [ ] JetBrains plugin

### 9.2 Medium Term (v0.11+)

- [ ] Distributed extraction for monorepos
- [ ] Graph federation across repositories
- [ ] LLM-powered semantic enrichment (opt-in)
- [ ] Natural language to GraphQL translator
- [ ] Automated architecture decision records (ADRs)

### 9.3 African Domain Roadmap

- [ ] More mobile money providers (MoMo, Paga, OPay, Wave, etc.)
- [ ] African central bank regulation feeds (auto-update)
- [ ] Swahili/Luganda/Amharic code comment extraction
- [ ] African data protection compliance (NDPA, POPIA, etc.)
- [ ] Agricultural value chain patterns
- [ ] Cross-border payment rail patterns

---

## 10. Conclusion

The Graphify Africa Enhanced fork substantially extends the original Graphify with:

1. **African Domain Intelligence** — 6 new extractors covering mobile money, FinTech compliance, healthcare, agriculture, government, and USSD/SMS patterns
2. **Enhanced MCP Server** — 6 new African-specific tools for developers building for African markets
3. **Benchmark Regression Detection** — SQLite-backed history with 5% threshold, trend analysis, CI integration
4. **Interactive Architecture Visualization** — React Flow diagram with 8 views, 30+ nodes, real-time filtering
5. **Professional Documentation Suite** — DESIGN_DOCUMENT, PORTFOLIO_CASE_STUDY, BEFORE_AFTER, interactive tree
6. **Hardened CI/CD** — TruffleHog, Semgrep, CycloneDX SBOM, OSV scanning, license checking

All improvements maintain full backward compatibility with the original Graphify while adding significant value for African developers and organizations building technology for African markets.

---

*Document Version: 1.0*
*Last Updated: 2026-12-13*
*Author: George Nakisisa*
*Company: GICT Africa Technologies*