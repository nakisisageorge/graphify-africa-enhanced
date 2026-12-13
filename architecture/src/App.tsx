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

interface GraphifyNodeData {
  label: string
  type: string
  category: string
  description?: string
  stats?: {
    nodes?: number
    edges?: number
    files?: number
    languages?: number
  }
  metadata?: Record<string, any>
}

type GraphifyNode = Node<GraphifyNodeData>

interface ViewConfig {
  id: string
  label: string
  description: string
  filter: (node: GraphifyNode) => boolean
}

// ──────────────────────────────────────────────────────────────────────────────
// Architecture Data
// ──────────────────────────────────────────────────────────────────────────────

const ARCHITECTURE_NODES: GraphifyNode[] = [
  // ─── Extraction Layer ───
  {
    id: 'extraction',
    type: 'category',
    position: { x: 100, y: 100 },
    data: {
      label: 'Extraction Pipeline',
      type: 'category',
      category: 'extraction',
      description: 'Tree-sitter based AST parsing for 40+ languages',
      stats: { languages: 40 },
    },
  },
  {
    id: 'tree-sitter',
    type: 'custom',
    position: { x: 100, y: 200 },
    data: {
      label: 'Tree-sitter Parsers',
      type: 'component',
      category: 'extraction',
      description: 'Incremental parsing, error recovery, 40+ language grammars',
    },
  },
  {
    id: 'extractors',
    type: 'custom',
    position: { x: 100, y: 300 },
    data: {
      label: 'Language Extractors',
      type: 'component',
      category: 'extraction',
      description: 'Python, JS/TS, Go, Rust, Java, C#, PHP, Ruby, Swift, Kotlin, etc.',
      stats: { languages: 35 },
    },
  },
  {
    id: 'config-extractors',
    type: 'custom',
    position: { x: 100, y: 400 },
    data: {
      label: 'Config Extractors',
      type: 'component',
      category: 'extraction',
      description: 'JSON, YAML, TOML, MCP configs, package manifests',
    },
  },
  {
    id: 'african-extractors',
    type: 'custom',
    position: { x: 100, y: 500 },
    data: {
      label: 'African Domain Extractors ★',
      type: 'component',
      category: 'extraction',
      description: 'Mobile Money SDKs, FinTech Compliance, Healthcare, USSD/SMS',
      stats: { languages: 6 },
    },
  },

  // ─── Processing Layer ───
  {
    id: 'processing',
    type: 'category',
    position: { x: 500, y: 100 },
    data: {
      label: 'Processing & Resolution',
      type: 'category',
      category: 'processing',
      description: 'Symbol resolution, cross-file imports, type inference',
    },
  },
  {
    id: 'symbol-resolution',
    type: 'custom',
    position: { x: 500, y: 200 },
    data: {
      label: 'Symbol Resolution',
      type: 'component',
      category: 'processing',
      description: 'Cross-file imports, type references, inheritance chains',
    },
  },
  {
    id: 'community-detection',
    type: 'custom',
    position: { x: 500, y: 300 },
    data: {
      label: 'Community Detection (Leiden)',
      type: 'component',
      category: 'processing',
      description: 'Modularity optimization, hierarchical clustering',
    },
  },
  {
    id: 'confidence-scoring',
    type: 'custom',
    position: { x: 500, y: 400 },
    data: {
      label: 'Confidence Scoring',
      type: 'component',
      category: 'processing',
      description: 'EXTRACTED/INFERRED/AMBIGUOUS edge classification',
    },
  },
  {
    id: 'cross-repo',
    type: 'custom',
    position: { x: 500, y: 500 },
    data: {
      label: 'Cross-Repo Resolution',
      type: 'component',
      category: 'processing',
      description: 'Monorepo support, dependency graph merging',
    },
  },

  // ─── Storage Layer ───
  {
    id: 'storage',
    type: 'category',
    position: { x: 900, y: 100 },
    data: {
      label: 'Storage & Indexing',
      type: 'category',
      category: 'storage',
      description: 'Graph persistence, trigram search, incremental updates',
    },
  },
  {
    id: 'graph-json',
    type: 'custom',
    position: { x: 900, y: 200 },
    data: {
      label: 'Graph JSON (NetworkX)',
      type: 'component',
      category: 'storage',
      description: 'Nodes, edges, communities, metadata, versioned schema',
    },
  },
  {
    id: 'trigram-index',
    type: 'custom',
    position: { x: 900, y: 300 },
    data: {
      label: 'Trigram Search Index',
      type: 'component',
      category: 'storage',
      description: 'Fuzzy matching, prefix search, multi-language tokenization',
    },
  },
  {
    id: 'learning-overlay',
    type: 'custom',
    position: { x: 900, y: 400 },
    data: {
      label: 'Learning Overlay',
      type: 'component',
      category: 'storage',
      description: 'Always-on memory layer, human annotations, rationale',
    },
  },
  {
    id: 'incremental-cache',
    type: 'custom',
    position: { x: 900, y: 500 },
    data: {
      label: 'Incremental Cache (AST)',
      type: 'component',
      category: 'storage',
      description: 'Content-addressable, file-hash based, parallel extraction',
    },
  },

  // ─── Query Layer ───
  {
    id: 'query',
    type: 'category',
    position: { x: 1300, y: 100 },
    data: {
      label: 'Query & Traversal',
      type: 'category',
      category: 'query',
      description: 'BFS/DFS traversal, natural language queries, path finding',
    },
  },
  {
    id: 'query-engine',
    type: 'custom',
    position: { x: 1300, y: 200 },
    data: {
      label: 'Query Engine',
      type: 'component',
      category: 'query',
      description: 'BM25 + graph traversal, token budget, context filters',
    },
  },
  {
    id: 'path-finding',
    type: 'custom',
    position: { x: 1300, y: 300 },
    data: {
      label: 'Shortest Path / Affected',
      type: 'component',
      category: 'query',
      description: 'Dijkstra, reverse traversal, blast radius analysis',
    },
  },
  {
    id: 'pr-impact',
    type: 'custom',
    position: { x: 1300, y: 400 },
    data: {
      label: 'PR Impact Analysis',
      type: 'component',
      category: 'query',
      description: 'CI status, community blast radius, merge risk',
    },
  },
  {
    id: 'benchmark-regression',
    type: 'custom',
    position: { x: 1300, y: 500 },
    data: {
      label: 'Benchmark Regression ★',
      type: 'component',
      category: 'query',
      description: 'SQLite history, 5% threshold, trend analysis, CI gate',
    },
  },

  // ─── Interface Layer ───
  {
    id: 'interface',
    type: 'category',
    position: { x: 1700, y: 100 },
    data: {
      label: 'Interfaces & Integrations',
      type: 'category',
      category: 'interface',
      description: 'CLI, MCP server, Agent skills, HTTP API, Web UI',
    },
  },
  {
    id: 'cli',
    type: 'custom',
    position: { x: 1700, y: 200 },
    data: {
      label: 'CLI (graphify)',
      type: 'component',
      category: 'interface',
      description: 'extract, query, path, affected, cluster, export, prs, serve',
    },
  },
  {
    id: 'mcp-server',
    type: 'custom',
    position: { x: 1700, y: 300 },
    data: {
      label: 'MCP Server (stdio/HTTP)',
      type: 'component',
      category: 'interface',
      description: '8 core tools + 6 African tools, project isolation, LRU cache',
    },
  },
  {
    id: 'agent-skills',
    type: 'custom',
    position: { x: 1700, y: 400 },
    data: {
      label: 'Agent Skills (20+)',
      type: 'component',
      category: 'interface',
      description: 'Claude Code, Cursor, Codex, Gemini, Cline, Kilo, etc.',
    },
  },
  {
    id: 'african-mcp-tools',
    type: 'custom',
    position: { x: 1700, y: 500 },
    data: {
      label: 'African MCP Tools ★',
      type: 'component',
      category: 'interface',
      description: 'Mobile Money, Currency, FinTech, Regulatory, USSD, Healthcare',
    },
  },
  {
    id: 'web-ui',
    type: 'custom',
    position: { x: 1700, y: 600 },
    data: {
      label: 'Web UI (React Flow)',
      type: 'component',
      category: 'interface',
      description: 'Interactive graph, architecture views, graph.html, GRAPH_REPORT.md',
    },
  },

  // ─── Exporters ───
  {
    id: 'exporters',
    type: 'category',
    position: { x: 2100, y: 100 },
    data: {
      label: 'Exporters & Output',
      type: 'category',
      category: 'exporters',
      description: 'HTML, JSON, GraphDB, Mermaid, Call flow diagrams',
    },
  },
  {
    id: 'html-exporter',
    type: 'custom',
    position: { x: 2100, y: 200 },
    data: {
      label: 'HTML Exporter',
      type: 'component',
      category: 'exporters',
      description: 'Interactive graph.html with clickable nodes, filters, search',
    },
  },
  {
    id: 'json-exporter',
    type: 'custom',
    position: { x: 2100, y: 300 },
    data: {
      label: 'JSON Exporter',
      type: 'component',
      category: 'exporters',
      description: 'Full graph dump, schema versioned, CI artifact',
    },
  },
  {
    id: 'mermaid-exporter',
    type: 'custom',
    position: { x: 2100, y: 400 },
    data: {
      label: 'Mermaid / Call Flow',
      type: 'component',
      category: 'exporters',
      description: 'Architecture diagrams, call graphs, PR documentation',
    },
  },
  {
    id: 'graphdb-exporter',
    type: 'custom',
    position: { x: 2100, y: 500 },
    data: {
      label: 'GraphDB (Neo4j/Janus)',
      type: 'component',
      category: 'exporters',
      description: 'Property graph export, Cypher queries, persistent storage',
    },
  },

  // ─── Security ───
  {
    id: 'security',
    type: 'category',
    position: { x: 2500, y: 100 },
    data: {
      label: 'Security & Privacy',
      type: 'category',
      category: 'security',
      description: 'Local-first, secret redaction, corpus isolation, no telemetry',
    },
  },
  {
    id: 'local-first',
    type: 'custom',
    position: { x: 2500, y: 200 },
    data: {
      label: 'Local-First Processing',
      type: 'component',
      category: 'security',
      description: 'No code leaves machine, optional LLM only for semantic pass',
    },
  },
  {
    id: 'secret-redaction',
    type: 'custom',
    position: { x: 2500, y: 300 },
    data: {
      label: 'Secret Redaction',
      type: 'component',
      category: 'security',
      description: 'API keys, tokens, passwords auto-redacted in extraction',
    },
  },
  {
    id: 'corpus-isolation',
    type: 'custom',
    position: { x: 2500, y: 400 },
    data: {
      label: 'Corpus Isolation',
      type: 'component',
      category: 'security',
      description: 'Path traversal protection, UNC blocking, scan root enforcement',
    },
  },
  {
    id: 'no-telemetry',
    type: 'custom',
    position: { x: 2500, y: 500 },
    data: {
      label: 'No Telemetry',
      type: 'component',
      category: 'security',
      description: 'Zero usage tracking, query logs local only, opt-in only',
    },
  },
]

const ARCHITECTURE_EDGES: Edge[] = [
  // Extraction → Processing
  { id: 'e1', source: 'tree-sitter', target: 'symbol-resolution', type: 'smoothstep', animated: true },
  { id: 'e2', source: 'extractors', target: 'symbol-resolution', type: 'smoothstep' },
  { id: 'e3', source: 'config-extractors', target: 'symbol-resolution', type: 'smoothstep' },
  { id: 'e4', source: 'african-extractors', target: 'symbol-resolution', type: 'smoothstep' },

  // Processing → Storage
  { id: 'e5', source: 'symbol-resolution', target: 'graph-json', type: 'smoothstep', animated: true },
  { id: 'e6', source: 'community-detection', target: 'graph-json', type: 'smoothstep' },
  { id: 'e7', source: 'confidence-scoring', target: 'graph-json', type: 'smoothstep' },
  { id: 'e8', source: 'cross-repo', target: 'graph-json', type: 'smoothstep' },

  // Storage → Query
  { id: 'e9', source: 'graph-json', target: 'query-engine', type: 'smoothstep', animated: true },
  { id: 'e10', source: 'trigram-index', target: 'query-engine', type: 'smoothstep' },
  { id: 'e11', source: 'learning-overlay', target: 'query-engine', type: 'smoothstep' },
  { id: 'e12', source: 'incremental-cache', target: 'query-engine', type: 'smoothstep' },

  // Query → Interface
  { id: 'e13', source: 'query-engine', target: 'cli', type: 'smoothstep', animated: true },
  { id: 'e14', source: 'query-engine', target: 'mcp-server', type: 'smoothstep' },
  { id: 'e15', source: 'path-finding', target: 'mcp-server', type: 'smoothstep' },
  { id: 'e16', source: 'pr-impact', target: 'cli', type: 'smoothstep' },
  { id: 'e17', source: 'benchmark-regression', target: 'cli', type: 'smoothstep' },

  // Interface → Exporters
  { id: 'e18', source: 'cli', target: 'html-exporter', type: 'smoothstep' },
  { id: 'e19', source: 'cli', target: 'json-exporter', type: 'smoothstep' },
  { id: 'e20', source: 'cli', target: 'mermaid-exporter', type: 'smoothstep' },
  { id: 'e21', source: 'mcp-server', target: 'graphdb-exporter', type: 'smoothstep' },

  // Security cross-cutting
  { id: 'e22', source: 'local-first', target: 'tree-sitter', type: 'smoothstep', style: { strokeDasharray: '5,5' } },
  { id: 'e23', source: 'secret-redaction', target: 'extractors', type: 'smoothstep', style: { strokeDasharray: '5,5' } },
  { id: 'e24', source: 'corpus-isolation', target: 'config-extractors', type: 'smoothstep', style: { strokeDasharray: '5,5' } },
  { id: 'e25', source: 'no-telemetry', target: 'cli', type: 'smoothstep', style: { strokeDasharray: '5,5' } },

  // African extensions
  { id: 'e26', source: 'african-extractors', target: 'african-mcp-tools', type: 'smoothstep', animated: true, style: { stroke: '#f78166' } },
  { id: 'e27', source: 'african-mcp-tools', target: 'mcp-server', type: 'smoothstep', style: { stroke: '#f78166' } },
  { id: 'e28', source: 'benchmark-regression', target: 'cli', type: 'smoothstep', style: { stroke: '#a371f7' } },
]

// ──────────────────────────────────────────────────────────────────────────────
// View Configurations
// ──────────────────────────────────────────────────────────────────────────────

const VIEWS: ViewConfig[] = [
  {
    id: 'full',
    label: 'Full System',
    description: 'Complete architecture with all layers',
    filter: () => true,
  },
  {
    id: 'extraction',
    label: 'Extraction Pipeline',
    description: 'Tree-sitter parsing, language extractors, config ingestion',
    filter: (n) => n.data.category === 'extraction' || n.type === 'category',
  },
  {
    id: 'processing',
    label: 'Processing & Resolution',
    description: 'Symbol resolution, community detection, confidence scoring',
    filter: (n) => n.data.category === 'processing' || n.type === 'category',
  },
  {
    id: 'storage',
    label: 'Storage & Indexing',
    description: 'Graph persistence, trigram search, incremental cache',
    filter: (n) => n.data.category === 'storage' || n.type === 'category',
  },
  {
    id: 'query',
    label: 'Query & Traversal',
    description: 'BFS/DFS, path finding, PR impact, benchmark regression',
    filter: (n) => n.data.category === 'query' || n.type === 'category',
  },
  {
    id: 'interface',
    label: 'Interfaces & Integrations',
    description: 'CLI, MCP server, Agent skills, Web UI, African tools',
    filter: (n) => n.data.category === 'interface' || n.type === 'category',
  },
  {
    id: 'african',
    label: 'African Extensions ★',
    description: 'Mobile Money, FinTech, Healthcare, USSD, Currency, Regulatory',
    filter: (n) => n.id.includes('african') || n.data.category === 'extraction' && n.id === 'african-extractors',
  },
  {
    id: 'security',
    label: 'Security & Privacy',
    description: 'Local-first, secret redaction, corpus isolation, no telemetry',
    filter: (n) => n.data.category === 'security' || n.type === 'category',
  },
]

// ──────────────────────────────────────────────────────────────────────────────
// Custom Node Component
// ──────────────────────────────────────────────────────────────────────────────

const categoryIcons: Record<string, React.ReactNode> = {
  extraction: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
      <polyline points="14 2 14 8 20 8" />
      <line x1="16" y1="13" x2="8" y2="13" />
      <line x1="16" y1="17" x2="8" y2="17" />
      <polyline points="10 9 9 9 8 9" />
    </svg>
  ),
  processing: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <polygon points="12 2 22 8.5 22 15.5 12 22 2 15.5 2 8.5" />
      <line x1="12" y1="22" x2="12" y2="15.5" />
      <polyline points="22 8.5 12 15.5 2 8.5" />
    </svg>
  ),
  storage: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <ellipse cx="12" cy="5" rx="9" ry="3" />
      <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3" />
      <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5" />
    </svg>
  ),
  query: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <circle cx="11" cy="11" r="8" />
      <line x1="21" y1="21" x2="16.65" y2="16.65" />
      <line x1="8" y1="8" x2="12" y2="12" />
      <line x1="12" y1="16" x2="12" y2="12" />
    </svg>
  ),
  interface: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="2" y="3" width="20" height="14" rx="2" />
      <path d="M8 21h8" />
      <path d="M12 17v4" />
    </svg>
  ),
  exporters: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
      <polyline points="17 8 12 3 7 8" />
      <line x1="12" y1="3" x2="12" y2="15" />
    </svg>
  ),
  security: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
      <path d="M9 12l2 2 4-4" />
    </svg>
  ),
  default: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
      <rect x="2" y="2" width="20" height="20" rx="2" />
    </svg>
  ),
}

const categoryColors: Record<string, string> = {
  extraction: '#58a6ff',
  processing: '#a371f7',
  storage: '#3fb950',
  query: '#d29922',
  interface: '#f78166',
  exporters: '#79b8ff',
  security: '#f85149',
}

function CategoryNode({ data }: { data: GraphifyNodeData }) {
  const color = categoryColors[data.category] || '#58a6ff'
  const Icon = categoryIcons[data.category] || categoryIcons.default

  return (
    <div className="graphify-node" style={{ borderColor: color }}>
      <div className="graphify-node-header">
        <div className="graphify-node-icon" style={{ color }}>
          {Icon}
        </div>
        <div className="graphify-node-title">{data.label}</div>
      </div>
      <div className="graphify-node-type" style={{ background: `${color}20`, color }}>
        {data.category.toUpperCase()}
      </div>
      {data.description && (
        <div style={{ fontSize: '12px', color: 'var(--color-text-secondary)', marginTop: '8px', lineHeight: 1.5 }}>
          {data.description}
        </div>
      )}
      {data.stats && (
        <div className="graphify-node-stats">
          {Object.entries(data.stats).map(([key, value]) => (
            <div key={key} className="graphify-node-stat">
              <span className="graphify-node-stat-value">{value}</span>
              <span>{key}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

function CustomNode({ data, selected }: { data: GraphifyNodeData; selected: boolean }) {
  const color = categoryColors[data.category] || '#58a6ff'

  return (
    <div className={`graphify-node ${selected ? 'selected' : ''}`} style={{ borderColor: color }}>
      <div className="graphify-node-header">
        <div className="graphify-node-type" style={{ background: `${color}20`, color }}>
          {data.type.toUpperCase()}
        </div>
        <div className="graphify-node-title">{data.label}</div>
      </div>
      {data.description && (
        <div style={{ fontSize: '12px', color: 'var(--color-text-secondary)', marginBottom: '8px', lineHeight: 1.5 }}>
          {data.description}
        </div>
      )}
      {data.stats && (
        <div className="graphify-node-stats">
          {Object.entries(data.stats).map(([key, value]) => (
            <div key={key} className="graphify-node-stat">
              <span className="graphify-node-stat-value">{value}</span>
              <span>{key}</span>
            </div>
          ))}
        </div>
      )}
      {data.metadata && (
        <details style={{ marginTop: '8px' }}>
          <summary style={{ fontSize: '11px', color: 'var(--color-text-secondary)', cursor: 'pointer' }}>
            Metadata
          </summary>
          <pre style={{ marginTop: '8px', fontSize: '10px', background: 'var(--color-bg)', padding: '8px', borderRadius: '4px', overflow: 'auto' }}>
            {JSON.stringify(data.metadata, null, 2)}
          </pre>
        </details>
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
  const [showLegend, setShowLegend] = useState(true)
  const [showStats, setShowStats] = useState(true)
  const reactFlowInstance = useReactFlow()

  const currentView = VIEWS.find(v => v.id === view) || VIEWS[0]

  const filteredNodes = useMemo(() => {
    return ARCHITECTURE_NODES.filter(n => currentView.filter(n))
  }, [view])

  const filteredEdges = useMemo(() => {
    const nodeIds = new Set(filteredNodes.map(n => n.id))
    return ARCHITECTURE_EDGES.filter(e => nodeIds.has(e.source) && nodeIds.has(e.target))
  }, [filteredNodes])

  const stats = useMemo(() => {
    const cats = new Set(filteredNodes.map(n => n.data.category))
    const components = filteredNodes.filter(n => n.type === 'custom').length
    const categories = filteredNodes.filter(n => n.type === 'category').length
    const edges = filteredEdges.length
    const african = filteredNodes.filter(n => n.id.includes('african')).length
    return { categories: cats.size, components, edges, african }
  }, [filteredNodes, filteredEdges])

  const onConnect = useCallback((params: Connection) => {
    // Not allowing user to create edges in this view
  }, [])

  const onNodeClick = useCallback((_, node: GraphifyNode) => {
    setSelectedNode(node.id)
    reactFlowInstance.setCenter(node.position.x, node.position.y, { zoom: 1.2 })
  }, [reactFlowInstance])

  const onPaneClick = useCallback(() => {
    setSelectedNode(null)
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
      <div className="toolbar" role="toolbar" aria-label="Graphify Architecture Controls">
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

        <div className="toolbar-group">
          <label className="toolbar-label" htmlFor="layout-select">Layout:</label>
          <select
            id="layout-select"
            className="toolbar-select"
            onChange={e => reactFlowInstance.setLayout({ name: e.target.value as any, animate: true })}
          >
            <option value="dagre">Hierarchical (Dagre)</option>
            <option value="elk">ELK</option>
            <option value="cose">CoSE</option>
            <option value="fcose">fCoSE</option>
          </select>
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
          <button
            className={`toolbar-btn ${showStats ? 'active' : ''}`}
            onClick={() => setShowStats(!showStats)}
            title="Toggle Stats"
            aria-label="Toggle Stats"
            aria-pressed={showStats}
          >
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}>
              <line x1="18" y1="20" x2="18" y2="10" />
              <line x1="12" y1="20" x2="12" y2="4" />
              <line x1="6" y1="20" x2="6" y2="16" />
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
          <Panel position="right" className="panel" style={{ width: 380 }}>
            <div className="panel-header">
              <h3 className="panel-title">Node Details</h3>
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
                const node = ARCHITECTURE_NODES.find(n => n.id === selectedNode)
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
                    {d.stats && (
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '12px', marginBottom: 16 }}>
                        {Object.entries(d.stats).map(([key, value]) => (
                          <div key={key} style={{
                            background: 'var(--color-bg-tertiary)',
                            padding: '8px 12px', borderRadius: 6,
                            border: '1px solid var(--color-border)'
                          }}>
                            <div style={{ fontSize: 18, fontWeight: 700, fontFamily: 'var(--font-mono)' }}>
                              {value}
                            </div>
                            <div style={{ fontSize: 10, color: 'var(--color-text-secondary)', textTransform: 'uppercase' }}>
                              {key}
                            </div>
                          </div>
                        ))}
                      </div>
                    )}
                    {d.metadata && (
                      <details>
                        <summary style={{ cursor: 'pointer', color: 'var(--color-text-secondary)', marginBottom: 8 }}>
                          Metadata
                        </summary>
                        <pre style={{
                          marginTop: 8, fontSize: 11, background: 'var(--color-bg)',
                          padding: 12, borderRadius: 6, overflow: 'auto',
                          border: '1px solid var(--color-border)'
                        }}>
                          {JSON.stringify(d.metadata, null, 2)}
                        </pre>
                      </details>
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
                  <span>Security / Cross-cutting</span>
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
              </div>
            </div>
          </Panel>
        )}

        {/* Stats Panel */}
        {showStats && (
          <Panel position="bottom-right" className="panel" style={{ width: 280 }}>
            <div className="panel-header">
              <h3 className="panel-title">Statistics</h3>
            </div>
            <div className="panel-content" style={{ padding: 12 }}>
              <div className="stats-grid">
                <div className="stat-card">
                  <div className="stat-card-label">Categories</div>
                  <div className="stat-card-value">{stats.categories}</div>
                </div>
                <div className="stat-card">
                  <div className="stat-card-label">Components</div>
                  <div className="stat-card-value">{stats.components}</div>
                </div>
                <div className="stat-card">
                  <div className="stat-card-label">Connections</div>
                  <div className="stat-card-value">{stats.edges}</div>
                </div>
                <div className="stat-card">
                  <div className="stat-card-label">African ★</div>
                  <div className="stat-card-value" style={{ color: '#f78166' }}>{stats.african}</div>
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
              Graphify Architecture
            </h1>
            <p style={{ color: 'var(--color-text-secondary)', fontSize: 16, maxWidth: 700 }}>
              AI-powered code knowledge graph with deterministic AST parsing, MCP server,
              20+ agent integrations, and African domain extensions.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App