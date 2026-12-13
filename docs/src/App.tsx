import React, { useState, useCallback, useMemo, useEffect } from 'react'
import {
  ReactFlow,
  Node,
  Edge,
  Background,
  Controls,
  Minimap,
  addEdge,
  Connection,
  NodeTypes,
  EdgeTypes,
  useReactFlow,
  Panel,
  Handle,
  Position,
  MarkerType,
} from 'reactflow'
import 'reactflow/dist/style.css'

// ──────────────────────────────────────────────────────────────────────────────
// Types
// ──────────────────────────────────────────────────────────────────────────────

interface DocNodeData {
  label: string
  type: string
  category: string
  description?: string
  links?: Array<{ label: string; url: string }>
}

type DocNode = Node<DocNodeData>

interface ViewConfig {
  id: string
  label: string
  description: string
  filter: (node: DocNode) => boolean
}

// ──────────────────────────────────────────────────────────────────────────────
// Documentation Tree Data
// ──────────────────────────────────────────────────────────────────────────────

const DOC_NODES: DocNode[] = [
  // Root
  {
    id: 'root',
    type: 'category',
    position: { x: 400, y: 50 },
    data: {
      label: 'Graphify Africa Enhanced Documentation',
      type: 'category',
      category: 'root',
      description: 'Complete documentation navigator for Graphify Africa Enhanced',
      links: [
        { label: 'GitHub Repo', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced' },
        { label: 'Original Graphify', url: 'https://github.com/Graphify-Labs/graphify' },
      ],
    },
  },

  // ─── Core Documentation ───
  {
    id: 'design-doc',
    type: 'custom',
    position: { x: 100, y: 200 },
    data: {
      label: 'DESIGN_DOCUMENT.md',
      type: 'document',
      category: 'core',
      description: 'Technical architecture, decisions, security, performance, scalability, deployment, future roadmap',
      links: [
        { label: 'View on GitHub', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/DESIGN_DOCUMENT.md' },
      ],
    },
  },
  {
    id: 'case-study',
    type: 'custom',
    position: { x: 100, y: 300 },
    data: {
      label: 'PORTFOLIO_CASE_STUDY.md',
      type: 'document',
      category: 'core',
      description: 'Business narrative: problem, research, weaknesses, engineering approach, improvements, results, lessons learned',
      links: [
        { label: 'View on GitHub', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/PORTFOLIO_CASE_STUDY.md' },
      ],
    },
  },
  {
    id: 'before-after',
    type: 'custom',
    position: { x: 100, y: 400 },
    data: {
      label: 'BEFORE_AFTER.md',
      type: 'document',
      category: 'core',
      description: 'Engineering comparison: architecture, features, security, performance, testing, docs, deployment — before vs after',
      links: [
        { label: 'View on GitHub', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/BEFORE_AFTER.md' },
      ],
    },
  },
  {
    id: 'readme',
    type: 'custom',
    position: { x: 100, y: 500 },
    data: {
      label: 'README.md',
      type: 'document',
      category: 'core',
      description: 'Project overview, installation, usage, configuration, MCP server, CLI, contributing',
      links: [
        { label: 'View on GitHub', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/README.md' },
      ],
    },
  },

  // ─── Architecture ───
  {
    id: 'architecture',
    type: 'category',
    position: { x: 700, y: 200 },
    data: {
      label: 'Architecture & Visualization',
      type: 'category',
      category: 'architecture',
      description: 'Interactive architecture visualization with 8 views, 30+ nodes',
      links: [
        { label: 'Live Architecture', url: 'https://nakisisageorge.github.io/graphify-africa-enhanced/architecture/' },
        { label: 'Source Code', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/tree/main/architecture' },
      ],
    },
  },
  {
    id: 'arch-full',
    type: 'custom',
    position: { x: 700, y: 300 },
    data: {
      label: 'Full System View',
      type: 'view',
      category: 'architecture',
      description: 'Complete architecture with all 7 layers: Extraction, Processing, Storage, Query, Interface, Exporters, Security',
    },
  },
  {
    id: 'arch-extraction',
    type: 'custom',
    position: { x: 700, y: 380 },
    data: {
      label: 'Extraction Pipeline',
      type: 'view',
      category: 'architecture',
      description: 'Tree-sitter parsers, 43 language extractors, config extractors, African domain extractors',
    },
  },
  {
    id: 'arch-processing',
    type: 'custom',
    position: { x: 700, y: 460 },
    data: {
      label: 'Processing & Resolution',
      type: 'view',
      category: 'architecture',
      description: 'Symbol resolution, community detection (Leiden), confidence scoring, cross-repo resolution',
    },
  },
  {
    id: 'arch-storage',
    type: 'custom',
    position: { x: 700, y: 540 },
    data: {
      label: 'Storage & Indexing',
      type: 'view',
      category: 'architecture',
      description: 'Graph JSON, trigram search index, learning overlay, incremental AST cache',
    },
  },
  {
    id: 'arch-query',
    type: 'custom',
    position: { x: 700, y: 620 },
    data: {
      label: 'Query & Traversal',
      type: 'view',
      category: 'architecture',
      description: 'BFS/DFS traversal, shortest path, PR impact analysis, benchmark regression detection',
    },
  },
  {
    id: 'arch-interface',
    type: 'custom',
    position: { x: 700, y: 700 },
    data: {
      label: 'Interfaces & Integrations',
      type: 'view',
      category: 'architecture',
      description: 'CLI, MCP server (14 tools), 20+ agent skills, Web UI, African MCP tools',
    },
  },
  {
    id: 'arch-african',
    type: 'custom',
    position: { x: 700, y: 780 },
    data: {
      label: 'African Extensions ★',
      type: 'view',
      category: 'architecture',
      description: 'Mobile money extractors, FinTech compliance, healthcare interop, USSD/SMS, African MCP tools',
    },
  },
  {
    id: 'arch-security',
    type: 'custom',
    position: { x: 700, y: 860 },
    data: {
      label: 'Security & Privacy',
      type: 'view',
      category: 'architecture',
      description: 'Local-first, secret redaction, corpus isolation, no telemetry, African SDK patterns',
    },
  },

  // ─── African Domain ───
  {
    id: 'african-domain',
    type: 'category',
    position: { x: 1200, y: 200 },
    data: {
      label: 'African Domain Intelligence',
      type: 'category',
      category: 'african',
      description: 'Mobile money, FinTech compliance, healthcare, agriculture, government, USSD/SMS',
      links: [
        { label: 'African Utilities', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/tree/main/graphify/african' },
        { label: 'African Extractors', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/tree/main/graphify/extractors/african' },
      ],
    },
  },
  {
    id: 'african-currencies',
    type: 'custom',
    position: { x: 1200, y: 300 },
    data: {
      label: 'African Currencies (23)',
      type: 'module',
      category: 'african',
      description: '23 African currencies with CFA franc euro-peg (XOF/XAF), formatting, conversion',
      links: [
        { label: 'Source', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/graphify/african/currencies.py' },
      ],
    },
  },
  {
    id: 'african-languages',
    type: 'custom',
    position: { x: 1200, y: 380 },
    data: {
      label: 'African Languages (7 + RTL)',
      type: 'module',
      category: 'african',
      description: 'Swahili, Luganda, Amharic, Hausa, Yoruba, Zulu, Xhosa with RTL support for Hausa Ajami',
      links: [
        { label: 'Source', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/graphify/african/languages.py' },
      ],
    },
  },
  {
    id: 'african-mobile-money',
    type: 'custom',
    position: { x: 1200, y: 460 },
    data: {
      label: 'Mobile Money Providers (18+)',
      type: 'module',
      category: 'african',
      description: 'M-Pesa, MTN MoMo, Airtel, Orange, Wave, Flutterwave, Paystack, Chipper, WorldRemit + 10 more across 30+ countries',
      links: [
        { label: 'Source', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/graphify/african/mobile_money.py' },
      ],
    },
  },
  {
    id: 'african-formatting',
    type: 'custom',
    position: { x: 1200, y: 540 },
    data: {
      label: 'Formatting Utilities',
      type: 'module',
      category: 'african',
      description: 'Numbers, dates, phones, addresses, currency formatting for African locales',
      links: [
        { label: 'Source', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/graphify/african/formatting.py' },
      ],
    },
  },
  {
    id: 'african-extractors',
    type: 'custom',
    position: { x: 1200, y: 620 },
    data: {
      label: 'African Extractors (2)',
      type: 'module',
      category: 'african',
      description: 'Mobile Money SDK extractor (10 providers, USSD, SIM toolkit) + FinTech Compliance (11 frameworks)',
      links: [
        { label: 'Mobile Money Extractor', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/graphify/extractors/african/mobile_money.py' },
        { label: 'FinTech Compliance Extractor', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/graphify/extractors/african/fintech_compliance.py' },
      ],
    },
  },
  {
    id: 'african-mcp-tools',
    type: 'custom',
    position: { x: 1200, y: 700 },
    data: {
      label: 'African MCP Tools (6)',
      type: 'module',
      category: 'african',
      description: 'Mobile money lookup, currency format, FinTech pattern detect, regulatory check, USSD analyzer, healthcare interop',
      links: [
        { label: 'MCP Server Source', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/graphify/serve.py' },
      ],
    },
  },

  // ─── Benchmark Regression ───
  {
    id: 'benchmark-regression',
    type: 'category',
    position: { x: 1700, y: 200 },
    data: {
      label: 'Benchmark Regression Detection',
      type: 'category',
      category: 'benchmark',
      description: 'SQLite-backed history, 5% threshold, trend analysis, CI integration',
      links: [
        { label: 'Source', url: 'https://github.com/nakisisageorge/graphify-africa-enhanced/blob/main/graphify/benchmark_regression.py' },
      ],
    },
  },
  {
    id: 'bench-db',
    type: 'custom',
    position: { x: 1700, y: 300 },
    data: {
      label: 'SQLite Database',
      type: 'module',
      category: 'benchmark',
      description: 'benchmarks table (category, value, unit, timestamp, commit, branch, metadata) + regression_alerts table',
    },
  },
  {
    id: 'bench-detector',
    type: 'custom',
    position: { x: 1700, y: 380 },
    data: {
      label: 'Regression Detector',
      type: 'module',
      category: 'benchmark',
      description: '5% threshold, median baseline over 50 runs, higher/lower-is-better per category, trend analysis',
    },
  },
  {
    id: 'bench-cli',
    type: 'custom',
    position: { x: 1700, y: 460 },
    data: {
      label: 'CLI Commands',
      type: 'module',
      category: 'benchmark',
      description: 'record, check, history, alerts — exit code 1 on regression for CI gates',
    },
  },
  {
    id: 'bench-categories',
    type: 'custom',
    position: { x: 1700, y: 540 },
    data: {
      label: 'Tracked Categories (7)',
      type: 'module',
      category: 'benchmark',
      description: 'recall@10, qa_accuracy, longmemeval, erpnext_cross_tool, extraction_latency_ms, graph_size_nodes, memory_usage_mb',
    },
  },
  {
    id: 'bench-ci',
    type: 'custom',
    position: { x: 1700, y: 620 },
    data: {
      label: 'CI Integration',
      type: 'module',
      category: 'benchmark',
      description: 'GitHub Actions workflow: benchmark.yml runs regression check, exits 1 on failure',
    },
  },

  // ─── Security ───
  {
    id: 'security',
    type: 'category',
    position: { x: 1700, y: 700 },
    data: {
      label: 'Enhanced Security CI/CD',
      type: 'category',
      category: 'security',
      description: 'TruffleHog, Semgrep, CycloneDX, OSV, License Check, Dependency Review',
    },
  },
  {
    id: 'sec-trufflehog',
    type: 'custom',
    position: { x: 1700, y: 780 },
    data: {
      label: 'TruffleHog',
      type: 'tool',
      category: 'security',
      description: 'Secret scanning (700+ detectors) including African SDK patterns',
    },
  },
  {
    id: 'sec-semgrep',
    type: 'custom',
    position: { x: 1700, y: 860 },
    data: {
      label: 'Semgrep',
      type: 'tool',
      category: 'security',
      description: 'Static analysis (OWASP Top 10, custom rules for African SDK security)',
    },
  },
  {
    id: 'sec-cyclonedx',
    type: 'custom',
    position: { x: 1700, y: 940 },
    data: {
      label: 'CycloneDX SBOM',
      type: 'tool',
      category: 'security',
      description: 'Software Bill of Materials generation (SPDX compatible) on every release',
    },
  },
  {
    id: 'sec-osv',
    type: 'custom',
    position: { x: 1700, y: 1020 },
    data: {
      label: 'OSV Scanner',
      type: 'tool',
      category: 'security',
      description: 'Vulnerability detection for Go, Python, npm, Cargo dependencies',
    },
  },
  {
    id: 'sec-license',
    type: 'custom',
    position: { x: 1700, y: 1100 },
    data: {
      label: 'License Check',
      type: 'tool',
      category: 'security',
      description: 'SPDX license compliance verification for all dependencies',
    },
  },
  {
    id: 'sec-dep-review',
    type: 'custom',
    position: { x: 1700, y: 1180 },
    data: {
      label: 'Dependency Review',
      type: 'tool',
      category: 'security',
      description: 'GitHub native supply chain security for PR dependency changes',
    },
  },

  // ─── Testing ───
  {
    id: 'testing',
    type: 'category',
    position: { x: 2200, y: 200 },
    data: {
      label: 'Testing & Quality',
      type: 'category',
      category: 'testing',
      description: 'Unit, integration, property-based, benchmark, security tests',
    },
  },
  {
    id: 'test-unit',
    type: 'custom',
    position: { x: 2200, y: 300 },
    data: {
      label: 'Unit Tests (85%)',
      type: 'test',
      category: 'testing',
      description: 'African utilities, extractors, regression detector, MCP tools',
    },
  },
  {
    id: 'test-integration',
    type: 'custom',
    position: { x: 2200, y: 380 },
    data: {
      label: 'Integration Tests (78%)',
      type: 'test',
      category: 'testing',
      description: 'MCP server, CLI, benchmark CLI, full extraction pipeline',
    },
  },
  {
    id: 'test-property',
    type: 'custom',
    position: { x: 2200, y: 460 },
    data: {
      label: 'Property-Based Tests (12)',
      type: 'test',
      category: 'testing',
      description: 'Currency formatting, phone validation, date formatting, regex patterns',
    },
  },
  {
    id: 'test-benchmark',
    type: 'custom',
    position: { x: 2200, y: 540 },
    data: {
      label: 'Benchmark Tests (7)',
      type: 'test',
      category: 'testing',
      description: 'recall@10, QA accuracy, LongMemEval, ERPNext, latency, graph size, memory',
    },
  },
  {
    id: 'test-security',
    type: 'custom',
    position: { x: 2200, y: 620 },
    data: {
      label: 'Security Tests (6)',
      type: 'test',
      category: 'testing',
      description: 'TruffleHog, Semgrep, CycloneDX, OSV, License Check, Dependency Review',
    },
  },
  {
    id: 'test-african',
    type: 'custom',
    position: { x: 2200, y: 700 },
    data: {
      label: 'African Tests (25+)',
      type: 'test',
      category: 'testing',
      description: 'Currency, languages, mobile money, formatting, extractors, MCP tools',
    },
  },

  // ─── CI/CD ───
  {
    id: 'cicd',
    type: 'category',
    position: { x: 2200, y: 780 },
    data: {
      label: 'CI/CD Pipelines',
      type: 'category',
      category: 'cicd',
      description: 'Test, lint, typecheck, security, benchmark, release automation',
    },
  },
  {
    id: 'ci-test',
    type: 'custom',
    position: { x: 2200, y: 860 },
    data: {
      label: 'ci.yml',
      type: 'workflow',
      category: 'cicd',
      description: 'pytest, ruff, pyright, coverage',
    },
  },
  {
    id: 'ci-security',
    type: 'custom',
    position: { x: 2200, y: 940 },
    data: {
      label: 'security.yml',
      type: 'workflow',
      category: 'cicd',
      description: 'TruffleHog, Semgrep, CycloneDX, OSV, License, Dep Review',
    },
  },
  {
    id: 'ci-benchmark',
    type: 'custom',
    position: { x: 2200, y: 1020 },
    data: {
      label: 'benchmark.yml',
      type: 'workflow',
      category: 'cicd',
      description: 'Regression detection gate (exit 1 on failure)',
    },
  },
  {
    id: 'ci-release',
    type: 'custom',
    position: { x: 2200, y: 1100 },
    data: {
      label: 'release.yml',
      type: 'workflow',
      category: 'cicd',
      description: 'Automated versioning, SBOM, artifact upload',
    },
  },

  // ─── Deployment ───
  {
    id: 'deployment',
    type: 'category',
    position: { x: 2700, y: 200 },
    data: {
      label: 'Deployment & Distribution',
      type: 'category',
      category: 'deployment',
      description: 'Local, CI/CD, Team Server, Web UI, Documentation',
    },
  },
  {
    id: 'deploy-local',
    type: 'custom',
    position: { x: 2700, y: 300 },
    data: {
      label: 'Local Developer',
      type: 'target',
      category: 'deployment',
      description: 'uv tool install graphifyy + African features',
    },
  },
  {
    id: 'deploy-ci',
    type: 'custom',
    position: { x: 2700, y: 380 },
    data: {
      label: 'CI/CD Pipeline',
      type: 'target',
      category: 'deployment',
      description: 'Full security + benchmark gates',
    },
  },
  {
    id: 'deploy-team',
    type: 'custom',
    position: { x: 2700, y: 460 },
    data: {
      label: 'Team Server',
      type: 'target',
      category: 'deployment',
      description: 'Docker + HTTP MCP + African tools',
    },
  },
  {
    id: 'deploy-web',
    type: 'custom',
    position: { x: 2700, y: 540 },
    data: {
      label: 'Web UI',
      type: 'target',
      category: 'deployment',
      description: 'Architecture visualization deployable to GitHub Pages/Vercel',
    },
  },
  {
    id: 'deploy-docs',
    type: 'custom',
    position: { x: 2700, y: 620 },
    data: {
      label: 'Documentation',
      type: 'target',
      category: 'deployment',
      description: 'GitHub Pages + interactive tree + architecture/',
    },
  },
  {
    id: 'deploy-sbom',
    type: 'custom',
    position: { x: 2700, y: 700 },
    data: {
      label: 'SBOM',
      type: 'target',
      category: 'deployment',
      description: 'CycloneDX on every release',
    },
  },
  {
    id: 'deploy-vuln',
    type: 'custom',
    position: { x: 2700, y: 780 },
    data: {
      label: 'Vulnerability Alerts',
      type: 'target',
      category: 'deployment',
      description: 'OSV scanning on every PR',
    },
  },
]

const DOC_EDGES: Edge[] = [
  // Root to Core
  { id: 'e1', source: 'root', target: 'design-doc', type: 'smoothstep', animated: true },
  { id: 'e2', source: 'root', target: 'case-study', type: 'smoothstep' },
  { id: 'e3', source: 'root', target: 'before-after', type: 'smoothstep' },
  { id: 'e4', source: 'root', target: 'readme', type: 'smoothstep' },

  // Root to Architecture
  { id: 'e5', source: 'root', target: 'architecture', type: 'smoothstep', animated: true },
  { id: 'e6', source: 'architecture', target: 'arch-full', type: 'smoothstep' },
  { id: 'e7', source: 'architecture', target: 'arch-extraction', type: 'smoothstep' },
  { id: 'e8', source: 'architecture', target: 'arch-processing', type: 'smoothstep' },
  { id: 'e9', source: 'architecture', target: 'arch-storage', type: 'smoothstep' },
  { id: 'e10', source: 'architecture', target: 'arch-query', type: 'smoothstep' },
  { id: 'e11', source: 'architecture', target: 'arch-interface', type: 'smoothstep' },
  { id: 'e12', source: 'architecture', target: 'arch-african', type: 'smoothstep', style: { stroke: '#f78166' } },
  { id: 'e13', source: 'architecture', target: 'arch-security', type: 'smoothstep' },

  // Root to African Domain
  { id: 'e14', source: 'root', target: 'african-domain', type: 'smoothstep', animated: true, style: { stroke: '#f78166' } },
  { id: 'e15', source: 'african-domain', target: 'african-currencies', type: 'smoothstep', style: { stroke: '#f78166' } },
  { id: 'e16', source: 'african-domain', target: 'african-languages', type: 'smoothstep', style: { stroke: '#f78166' } },
  { id: 'e17', source: 'african-domain', target: 'african-mobile-money', type: 'smoothstep', style: { stroke: '#f78166' } },
  { id: 'e18', source: 'african-domain', target: 'african-formatting', type: 'smoothstep', style: { stroke: '#f78166' } },
  { id: 'e19', source: 'african-domain', target: 'african-extractors', type: 'smoothstep', style: { stroke: '#f78166' } },
  { id: 'e20', source: 'african-domain', target: 'african-mcp-tools', type: 'smoothstep', style: { stroke: '#f78166' } },

  // Cross-links: Architecture → African Domain
  { id: 'e21', source: 'arch-african', target: 'african-extractors', type: 'smoothstep', style: { stroke: '#f78166', strokeDasharray: '5,5' } },
  { id: 'e22', source: 'arch-interface', target: 'african-mcp-tools', type: 'smoothstep', style: { stroke: '#f78166', strokeDasharray: '5,5' } },

  // Root to Benchmark Regression
  { id: 'e23', source: 'root', target: 'benchmark-regression', type: 'smoothstep', animated: true, style: { stroke: '#a371f7' } },
  { id: 'e24', source: 'benchmark-regression', target: 'bench-db', type: 'smoothstep', style: { stroke: '#a371f7' } },
  { id: 'e25', source: 'benchmark-regression', target: 'bench-detector', type: 'smoothstep', style: { stroke: '#a371f7' } },
  { id: 'e26', source: 'benchmark-regression', target: 'bench-cli', type: 'smoothstep', style: { stroke: '#a371f7' } },
  { id: 'e27', source: 'benchmark-regression', target: 'bench-categories', type: 'smoothstep', style: { stroke: '#a371f7' } },
  { id: 'e28', source: 'benchmark-regression', target: 'bench-ci', type: 'smoothstep', style: { stroke: '#a371f7' } },

  // Cross-links: Architecture → Benchmark
  { id: 'e29', source: 'arch-query', target: 'bench-detector', type: 'smoothstep', style: { stroke: '#a371f7', strokeDasharray: '5,5' } },
  { id: 'e30', source: 'arch-interface', target: 'bench-cli', type: 'smoothstep', style: { stroke: '#a371f7', strokeDasharray: '5,5' } },

  // Root to Security
  { id: 'e31', source: 'root', target: 'security', type: 'smoothstep', animated: true, style: { stroke: '#f85149' } },
  { id: 'e32', source: 'security', target: 'sec-trufflehog', type: 'smoothstep', style: { stroke: '#f85149' } },
  { id: 'e33', source: 'security', target: 'sec-semgrep', type: 'smoothstep', style: { stroke: '#f85149' } },
  { id: 'e34', source: 'security', target: 'sec-cyclonedx', type: 'smoothstep', style: { stroke: '#f85149' } },
  { id: 'e35', source: 'security', target: 'sec-osv', type: 'smoothstep', style: { stroke: '#f85149' } },
  { id: 'e36', source: 'security', target: 'sec-license', type: 'smoothstep', style: { stroke: '#f85149' } },
  { id: 'e37', source: 'security', target: 'sec-dep-review', type: 'smoothstep', style: { stroke: '#f85149' } },

  // Cross-links: Architecture → Security
  { id: 'e38', source: 'arch-security', target: 'sec-trufflehog', type: 'smoothstep', style: { stroke: '#f85149', strokeDasharray: '5,5' } },
  { id: 'e39', source: 'arch-security', target: 'sec-cyclonedx', type: 'smoothstep', style: { stroke: '#f85149', strokeDasharray: '5,5' } },

  // Root to Testing
  { id: 'e40', source: 'root', target: 'testing', type: 'smoothstep', animated: true, style: { stroke: '#3fb950' } },
  { id: 'e41', source: 'testing', target: 'test-unit', type: 'smoothstep', style: { stroke: '#3fb950' } },
  { id: 'e42', source: 'testing', target: 'test-integration', type: 'smoothstep', style: { stroke: '#3fb950' } },
  { id: 'e43', source: 'testing', target: 'test-property', type: 'smoothstep', style: { stroke: '#3fb950' } },
  { id: 'e44', source: 'testing', target: 'test-benchmark', type: 'smoothstep', style: { stroke: '#3fb950' } },
  { id: 'e45', source: 'testing', target: 'test-security', type: 'smoothstep', style: { stroke: '#3fb950' } },
  { id: 'e46', source: 'testing', target: 'test-african', type: 'smoothstep', style: { stroke: '#3fb950' } },

  // Root to CI/CD
  { id: 'e47', source: 'root', target: 'cicd', type: 'smoothstep', animated: true, style: { stroke: '#d29922' } },
  { id: 'e48', source: 'cicd', target: 'ci-test', type: 'smoothstep', style: { stroke: '#d29922' } },
  { id: 'e49', source: 'cicd', target: 'ci-security', type: 'smoothstep', style: { stroke: '#d29922' } },
  { id: 'e50', source: 'cicd', target: 'ci-benchmark', type: 'smoothstep', style: { stroke: '#d29922' } },
  { id: 'e51', source: 'cicd', target: 'ci-release', type: 'smoothstep', style: { stroke: '#d29922' } },

  // Cross-links: Security → CI/CD
  { id: 'e52', source: 'security', target: 'ci-security', type: 'smoothstep', style: { stroke: '#d29922', strokeDasharray: '5,5' } },
  { id: 'e53', source: 'benchmark-regression', target: 'ci-benchmark', type: 'smoothstep', style: { stroke: '#a371f7', strokeDasharray: '5,5' } },

  // Root to Deployment
  { id: 'e54', source: 'root', target: 'deployment', type: 'smoothstep', animated: true, style: { stroke: '#79b8ff' } },
  { id: 'e55', source: 'deployment', target: 'deploy-local', type: 'smoothstep', style: { stroke: '#79b8ff' } },
  { id: 'e56', source: 'deployment', target: 'deploy-ci', type: 'smoothstep', style: { stroke: '#79b8ff' } },
  { id: 'e57', source: 'deployment', target: 'deploy-team', type: 'smoothstep', style: { stroke: '#79b8ff' } },
  { id: 'e58', source: 'deployment', target: 'deploy-web', type: 'smoothstep', style: { stroke: '#79b8ff' } },
  { id: 'e59', source: 'deployment', target: 'deploy-docs', type: 'smoothstep', style: { stroke: '#79b8ff' } },
  { id: 'e60', source: 'deployment', target: 'deploy-sbom', type: 'smoothstep', style: { stroke: '#79b8ff' } },
  { id: 'e61', source: 'deployment', target: 'deploy-vuln', type: 'smoothstep', style: { stroke: '#79b8ff' } },

  // Cross-links
  { id: 'e62', source: 'ci-release', target: 'deploy-sbom', type: 'smoothstep', style: { stroke: '#79b8ff', strokeDasharray: '5,5' } },
  { id: 'e63', source: 'ci-security', target: 'deploy-vuln', type: 'smoothstep', style: { stroke: '#d29922', strokeDasharray: '5,5' } },
  { id: 'e64', source: 'arch-interface', target: 'deploy-web', type: 'smoothstep', style: { stroke: '#79b8ff', strokeDasharray: '5,5' } },
  { id: 'e65', source: 'cicd', target: 'deploy-ci', type: 'smoothstep', style: { stroke: '#79b8ff', strokeDasharray: '5,5' } },
  { id: 'e66', source: 'security', target: 'deploy-sbom', type: 'smoothstep', style: { stroke: '#f85149', strokeDasharray: '5,5' } },
]

// ──────────────────────────────────────────────────────────────────────────────
// View Configurations
// ──────────────────────────────────────────────────────────────────────────────

const VIEWS: ViewConfig[] = [
  {
    id: 'full',
    label: 'Full Tree',
    description: 'Complete documentation tree with all 80+ nodes',
    filter: () => true,
  },
  {
    id: 'core',
    label: 'Core Docs',
    description: 'DESIGN_DOCUMENT, PORTFOLIO_CASE_STUDY, BEFORE_AFTER, README',
    filter: (n) => n.data.category === 'core' || n.type === 'category',
  },
  {
    id: 'architecture',
    label: 'Architecture',
    description: 'Architecture visualization with 8 views and 30+ nodes',
    filter: (n) => n.data.category === 'architecture' || n.type === 'category',
  },
  {
    id: 'african',
    label: 'African Domain ★',
    description: 'Currencies, languages, mobile money, formatting, extractors, MCP tools',
    filter: (n) => n.data.category === 'african' || n.type === 'category',
  },
  {
    id: 'benchmark',
    label: 'Benchmark Regression',
    description: 'SQLite DB, detector, CLI, categories, CI integration',
    filter: (n) => n.data.category === 'benchmark' || n.type === 'category',
  },
  {
    id: 'security',
    label: 'Security',
    description: 'TruffleHog, Semgrep, CycloneDX, OSV, License, Dependency Review',
    filter: (n) => n.data.category === 'security' || n.type === 'category',
  },
  {
    id: 'testing',
    label: 'Testing',
    description: 'Unit, integration, property-based, benchmark, security, African tests',
    filter: (n) => n.data.category === 'testing' || n.type === 'category',
  },
  {
    id: 'cicd',
    label: 'CI/CD',
    description: 'Test, lint, typecheck, security, benchmark, release workflows',
    filter: (n) => n.data.category === 'cicd' || n.type === 'category',
  },
  {
    id: 'deployment',
    label: 'Deployment',
    description: 'Local, CI/CD, Team Server, Web UI, Documentation, SBOM, Vulnerability',
    filter: (n) => n.data.category === 'deployment' || n.type === 'category',
  },
]

// ──────────────────────────────────────────────────────────────────────────────
// Custom Node Component
// ──────────────────────────────────────────────────────────────────────────────

const categoryIcons: Record<string, React.ReactNode> = {
  root: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <circle cx="12" cy="12" r="10" />
      <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z" />
    </svg>
  ),
  core: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
      <polyline points="14 2 14 8 20 8" />
      <line x1="16" y1="13" x2="8" y2="13" />
      <line x1="16" y1="17" x2="8" y2="17" />
    </svg>
  ),
  architecture: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="3" y="3" width="7" height="7" rx="1" />
      <rect x="14" y="3" width="7" height="7" rx="1" />
      <rect x="3" y="14" width="7" height="7" rx="1" />
      <rect x="14" y="14" width="7" height="7" rx="1" />
    </svg>
  ),
  african: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <circle cx="12" cy="12" r="10" />
      <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z" />
      <line x1="2" y1="12" x2="22" y2="12" />
      <line x1="12" y1="2" x2="12" y2="22" />
    </svg>
  ),
  benchmark: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <line x1="18" y1="20" x2="18" y2="10" />
      <line x1="12" y1="20" x2="12" y2="4" />
      <line x1="6" y1="20" x2="6" y2="16" />
    </svg>
  ),
  security: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
      <path d="M9 12l2 2 4-4" />
    </svg>
  ),
  testing: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <polygon points="12 2 22 8.5 22 15.5 12 22 2 15.5 2 8.5" />
      <line x1="12" y1="22" x2="12" y2="15.5" />
      <polyline points="22 8.5 12 15.5 2 8.5" />
    </svg>
  ),
  cicd: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z" />
      <polyline points="3.27 6.96 12 12.01 20.73 6.96" />
      <line x1="12" y1="22.08" x2="12" y2="12" />
    </svg>
  ),
  deployment: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
      <polyline points="17 8 12 3 7 8" />
      <line x1="12" y1="3" x2="12" y2="15" />
    </svg>
  ),
  document: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
      <polyline points="14 2 14 8 20 8" />
      <line x1="16" y1="13" x2="8" y2="13" />
      <line x1="16" y1="17" x2="8" y2="17" />
      <polyline points="10 9 9 9 8 9" />
    </svg>
  ),
  category: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="3" y="3" width="7" height="7" rx="1" />
      <rect x="14" y="3" width="7" height="7" rx="1" />
      <rect x="3" y="14" width="7" height="7" rx="1" />
      <rect x="14" y="14" width="7" height="7" rx="1" />
    </svg>
  ),
  module: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="2" y="3" width="20" height="14" rx="2" />
      <path d="M8 21h8" />
      <path d="M12 17v4" />
    </svg>
  ),
  view: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <circle cx="11" cy="11" r="8" />
      <line x1="21" y1="21" x2="16.65" y2="16.65" />
      <line x1="8" y1="8" x2="12" y2="12" />
      <line x1="12" y1="16" x2="12" y2="12" />
    </svg>
  ),
  module: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="2" y="3" width="20" height="14" rx="2" />
      <path d="M8 21h8" />
      <path d="M12 17v4" />
    </svg>
  ),
  tool: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z" />
    </svg>
  ),
  workflow: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="3" y="3" width="7" height="7" rx="1" />
      <rect x="14" y="3" width="7" height="7" rx="1" />
      <rect x="3" y="14" width="7" height="7" rx="1" />
      <rect x="14" y="14" width="7" height="7" rx="1" />
      <line x1="6.5" y1="10" x2="17.5" y2="10" />
      <line x1="6.5" y1="17" x2="17.5" y2="17" />
    </svg>
  ),
  target: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <circle cx="12" cy="12" r="10" />
      <circle cx="12" cy="12" r="6" />
      <circle cx="12" cy="12" r="2" />
    </svg>
  ),
  test: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M9 11l3 3L22 4" />
      <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11" />
    </svg>
  ),
  workflow: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="3" y="3" width="7" height="7" rx="1" />
      <rect x="14" y="3" width="7" height="7" rx="1" />
      <rect x="3" y="14" width="7" height="7" rx="1" />
      <rect x="14" y="14" width="7" height="7" rx="1" />
      <line x1="6.5" y1="10" x2="17.5" y2="10" />
      <line x1="6.5" y1="17" x2="17.5" y2="17" />
    </svg>
  ),
  default: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="2" y="2" width="20" height="20" rx="2" />
    </svg>
  ),
}

const categoryColors: Record<string, string> = {
  root: '#58a6ff',
  core: '#58a6ff',
  architecture: '#a371f7',
  african: '#f78166',
  benchmark: '#a371f7',
  security: '#f85149',
  testing: '#3fb950',
  cicd: '#d29922',
  deployment: '#79b8ff',
}

function CategoryNode({ data }: { data: DocNodeData }) {
  const color = categoryColors[data.category] || '#58a6ff'
  const Icon = categoryIcons[data.category] || categoryIcons.default

  return (
    <div className="doc-node" style={{ borderColor: color }}>
      <div className="doc-node-header">
        <div className="doc-node-icon" style={{ color }}>
          {Icon}
        </div>
        <div className="doc-node-title">{data.label}</div>
      </div>
      <div className="doc-node-type" style={{ background: `${color}20`, color }}>
        {data.category.toUpperCase()}
      </div>
      {data.description && (
        <div className="doc-node-description">{data.description}</div>
      )}
      {data.links && data.links.length > 0 && (
        <div className="doc-node-links">
          {data.links.map((link, i) => (
            <a key={i} href={link.url} target="_blank" rel="noopener noreferrer" className="doc-link">
              {link.label}
            </a>
          ))}
        </div>
      )}
    </div>
  )
}

function CustomNode({ data, selected }: { data: DocNodeData; selected: boolean }) {
  const color = categoryColors[data.category] || '#58a6ff'

  return (
    <div className={`doc-node ${selected ? 'selected' : ''}`} style={{ borderColor: color }}>
      <div className="doc-node-header">
        <div className="doc-node-type" style={{ background: `${color}20`, color }}>
          {data.type.toUpperCase()}
        </div>
        <div className="doc-node-title">{data.label}</div>
      </div>
      {data.description && (
        <div className="doc-node-description">{data.description}</div>
      )}
      {data.links && data.links.length > 0 && (
        <div className="doc-node-links">
          {data.links.map((link, i) => (
            <a key={i} href={link.url} target="_blank" rel="noopener noreferrer" className="doc-link">
              {link.label}
            </a>
          ))}
        </div>
      )}
    </div>
  )
}

const nodeTypes: NodeTypes = {
  category: CategoryNode,
  custom: CustomNode,
}

const edgeTypes: EdgeTypes = {
  smoothstep: undefined, // use default
}

// ──────────────────────────────────────────────────────────────────────────────
// Main App Component
// ──────────────────────────────────────────────────────────────────────────────

function App() {
  const [view, setView] = useState('full')
  const [selectedNode, setSelectedNode] = useState<string | null>(null)
  const [searchQuery, setSearchQuery] = useState('')
  const [showLegend, setShowLegend] = useState(true)
  const reactFlowInstance = useReactFlow()

  const currentView = VIEWS.find(v => v.id === view) || VIEWS[0]

  const filteredNodes = useMemo(() => {
    let nodes = DOC_NODES
    if (searchQuery.trim()) {
      const query = searchQuery.toLowerCase()
      nodes = nodes.filter(n =>
        n.data.label.toLowerCase().includes(query) ||
        n.data.description?.toLowerCase().includes(query) ||
        n.data.category.toLowerCase().includes(query)
      )
    } else {
      nodes = nodes.filter(n => currentView.filter(n))
    }
    return nodes
  }, [view, searchQuery])

  const filteredEdges = useMemo(() => {
    const nodeIds = new Set(filteredNodes.map(n => n.id))
    return DOC_EDGES.filter(e => nodeIds.has(e.source) && nodeIds.has(e.target))
  }, [filteredNodes])

  const onConnect = useCallback((params: Connection) => {
    // Not allowing user to create edges in this view
  }, [])

  const onNodeClick = useCallback((_, node: DocNode) => {
    setSelectedNode(node.id)
    reactFlowInstance.setCenter(node.position.x, node.position.y, { zoom: 1.2 })
  }, [reactFlowInstance])

  const onPaneClick = useCallback(() => {
    setSelectedNode(null)
    setSearchQuery('')
  }, [])

  const fitView = useCallback(() => {
    reactFlowInstance.fitView({ padding: 0.1, duration: 500 })
  }, [reactFlowInstance])

  const resetView = useCallback(() => {
    reactFlowInstance.setViewport({ x: 0, y: 0, zoom: 1 }, { duration: 500 })
  }, [reactFlowInstance])

  return (
    <div style={{ height: '100vh', display: 'flex', flexDirection: 'column' }}>
      {/* Toolbar */}
      <div className="toolbar" role="toolbar" aria-label="Graphify Documentation Controls">
        <div className="toolbar-group">
          <span className="toolbar-label" style={{ fontWeight: 700, fontSize: 16, color: '#58a6ff' }}>
            Graphify Africa Enhanced Docs
          </span>
        </div>

        <div className="toolbar-group" style={{ flex: 1, maxWidth: 400 }}>
          <div className="search-box">
            <svg className="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2} width="18" height="18">
              <circle cx="11" cy="11" r="8" />
              <line x1="21" y1="21" x2="16.65" y2="16.65" />
            </svg>
            <input
              type="text"
              className="search-input"
              placeholder="Search documentation..."
              value={searchQuery}
              onChange={e => setSearchQuery(e.target.value)}
              aria-label="Search documentation"
            />
          </div>
        </div>

        <div className="toolbar-group">
          <span className="toolbar-label">View:</span>
          <div className="view-tabs" role="tablist">
            {VIEWS.map(v => (
              <button
                key={v.id}
                className={`view-tab ${view === v.id ? 'active' : ''}`}
                onClick={() => setView(v.id)}
                role="tab"
                aria-selected={view === v.id}
                title={v.description}
              >
                {v.label}
              </button>
            ))}
          </div>
        </div>

        <div className="toolbar-group">
          <button className="toolbar-btn" onClick={fitView} title="Fit View" aria-label="Fit View">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
              <rect x="3" y="3" width="18" height="18" rx="2" />
              <path d="M9 3v18M15 3v18M3 9h18M3 15h18" />
            </svg>
          </button>
          <button className="toolbar-btn" onClick={resetView} title="Reset View" aria-label="Reset View">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
              <path d="M3 12h18M3 6h18M3 18h18" />
            </svg>
          </button>
        </div>

        <div className="toolbar-group" style={{ marginLeft: 'auto' }}>
          <button
            className={`toolbar-btn ${showLegend ? 'active' : ''}`}
            onClick={() => setShowLegend(!showLegend)}
            title="Toggle Legend"
            aria-label="Toggle Legend"
            aria-pressed={showLegend}
          >
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
              <rect x="3" y="3" width="18" height="18" rx="2" />
              <line x1="9" y1="9" x2="15" y2="15" />
              <line x1="15" y1="9" x2="9" y2="15" />
            </svg>
          </button>
        </div>
      </div>

      {/* Main React Flow */}
      <div style={{ flex: 1, position: 'relative' }}>
        <ReactFlow
          nodes={filteredNodes}
          edges={filteredEdges}
          nodeTypes={nodeTypes}
          edgeTypes={edgeTypes}
          onConnect={onConnect}
          onNodeClick={onNodeClick}
          onPaneClick={onPaneClick}
          fitView={false}
          attributionPosition="bottom-right"
          proOptions={{ hideAttribution: true }}
        >
          <Background
            variant="dots"
            gap={16}
            size={1}
            color="var(--color-border)"
          />
          <Controls />
          <Minimap
            nodeColor={node => categoryColors[node.data.category] || '#58a6ff'}
            maskColor="rgba(88, 166, 255, 0.15)"
          />
        </ReactFlow>

        {/* Selected Node Panel */}
        {selectedNode && (
          <Panel position="right" className="panel" style={{ width: 400 }}>
            <div className="panel-header">
              <h3 className="panel-title">Document Details</h3>
              <button
                className="toolbar-btn"
                onClick={() => setSelectedNode(null)}
                aria-label="Close panel"
              >
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
                  <line x1="18" y1="6" x2="6" y2="18" />
                  <line x1="6" y1="6" x2="18" y2="18" />
                </svg>
              </button>
            </div>
            <div className="panel-content">
              {(() => {
                const node = DOC_NODES.find(n => n.id === selectedNode)
                if (!node) return null
                const d = node.data
                return (
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '16px' }}>
                      <div style={{
                        width: 40, height: 40, borderRadius: 8,
                        background: `${categoryColors[d.category] || '#58a6ff'}20`,
                        display: 'flex', alignItems: 'center', justifyContent: 'center',
                        color: categoryColors[d.category] || '#58a6ff'
                      }}>
                        {categoryIcons[d.category] || categoryIcons.default}
                      </div>
                      <div>
                        <h4 style={{ fontSize: 16, fontWeight: 600 }}>{d.label}</h4>
                        <span style={{
                          fontSize: 11, textTransform: 'uppercase',
                          background: `${categoryColors[d.category] || '#58a6ff'}20`,
                          color: categoryColors[d.category] || '#58a6ff',
                          padding: '2px 8px', borderRadius: 4
                        }}>
                          {d.type}
                        </span>
                      </div>
                    </div>
                    {d.description && (
                      <p style={{ color: 'var(--color-text-secondary)', lineHeight: 1.6, marginBottom: 16 }}>
                        {d.description}
                      </p>
                    )}
                    {d.links && d.links.length > 0 && (
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
                        {d.links.map((link, i) => (
                          <a key={i} href={link.url} target="_blank" rel="noopener noreferrer" className="doc-link" style={{ fontSize: 13, padding: '6px 12px' }}>
                            {link.label}
                          </a>
                        ))}
                      </div>
                    )}
                  </div>
                )
              })()}
            </div>
          </Panel>
        )}

        {/* Legend */}
        {showLegend && (
          <Panel position="bottom-left" className="panel" style={{ width: 320 }}>
            <div className="panel-header">
              <h3 className="panel-title">Legend</h3>
            </div>
            <div className="panel-content" style={{ padding: 12 }}>
              <div className="legend">
                {Object.entries(categoryColors).map(([cat, color]) => (
                  <div key={cat} className="legend-item">
                    <div className="legend-color" style={{ background: color }} />
                    <span>{cat.charAt(0).toUpperCase() + cat.slice(1)}</span>
                  </div>
                ))}
                <div className="legend-item">
                  <div className="legend-color" style={{
                    width: 24, height: 2, background: 'var(--color-border)',
                    borderRadius: 1
                  }} />
                  <span>Standard Edge</span>
                </div>
                <div className="legend-item">
                  <div className="legend-color" style={{
                    width: 24, height: 2, background: 'var(--color-accent)',
                    borderRadius: 1
                  }} />
                  <span>Animated / Primary Flow</span>
                </div>
                <div className="legend-item">
                  <div className="legend-color" style={{
                    width: 24, height: 2, background: 'var(--color-border)',
                    borderRadius: 1, borderTop: '2px dashed var(--color-border)'
                  }} />
                  <span>Cross-cutting / Reference</span>
                </div>
                <div className="legend-item">
                  <div className="legend-color" style={{
                    width: 24, height: 2, background: '#f78166',
                    borderRadius: 1
                  }} />
                  <span>African Extensions ★</span>
                </div>
                <div className="legend-item">
                  <div className="legend-color" style={{
                    width: 24, height: 2, background: '#a371f7',
                    borderRadius: 1
                  }} />
                  <span>Benchmark Regression</span>
                </div>
                <div className="legend-item">
                  <div className="legend-color" style={{
                    width: 24, height: 2, background: '#f85149',
                    borderRadius: 1
                  }} />
                  <span>Security</span>
                </div>
              </div>
            </div>
          </Panel>
        )}

        {/* Header Overlay */}
        <div style={{
          position: 'absolute', top: 0, left: 0, right: 0,
          padding: '20px 24px', pointerEvents: 'none',
          background: 'linear-gradient(180deg, rgba(13,17,23,0.95) 0%, transparent 100%)',
          zIndex: 10
        }}>
          <div style={{ maxWidth: '1200px', margin: '0 auto', pointerEvents: 'auto' }}>
            <h1 style={{ fontSize: 28, fontWeight: 700, marginBottom: 4 }}>
              Graphify Africa Enhanced — Documentation Tree
            </h1>
            <p style={{ color: 'var(--color-text-secondary)', fontSize: 16, maxWidth: 800 }}>
              Interactive documentation navigator for Graphify Africa Enhanced.
              Explore 80+ nodes across 10 categories: Core Docs, Architecture, African Domain, Benchmark Regression, Security, Testing, CI/CD, Deployment.
              <br /><br />
              <strong>Tip:</strong> Use the search box to filter nodes. Click a node for details and links. Use the view tabs to filter by category.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App