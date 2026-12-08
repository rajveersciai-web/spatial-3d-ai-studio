import React from 'react';
import { Layers, Cpu, Shield, Zap, Activity } from 'lucide-react';

export const SystemArchitecture: React.FC = () => {
  return (
    <div className="architecture-page">
      <div className="arch-hero">
        <div className="badge" style={{ margin: '0 auto' }}>
          <Layers size={14} /> Telemetry & Infrastructure
        </div>
        <h2>System Architecture</h2>
        <p>
          Inspect the enterprise-grade multi-tenant request pipeline, low-latency neural routing nodes, and zero-trust security guardrails.
        </p>
      </div>

      <div className="pipeline-diagram glass-panel">
        <h3 style={{ fontSize: '1.25rem', fontWeight: 600, display: 'flex', alignItems: 'center', gap: '0.5rem', color: '#fff' }}>
          <Activity size={18} color="#22d3ee" /> Multi-Tenant Request Pipeline
        </h3>
        <div className="pipeline-steps">
          <div className="pipeline-node">
            <span className="pipeline-node-title">1. Intent Gateway</span>
            <span className="pipeline-node-sub">TLS 1.3 / OAuth2</span>
          </div>
          <span className="pipeline-arrow">→</span>
          <div className="pipeline-node">
            <span className="pipeline-node-title">2. Semantic Vector Match</span>
            <span className="pipeline-node-sub">FastAPI Embedding Cluster</span>
          </div>
          <span className="pipeline-arrow">→</span>
          <div className="pipeline-node">
            <span className="pipeline-node-title">3. Neural Worker Pool</span>
            <span className="pipeline-node-sub">Async GPU Orchestrator</span>
          </div>
          <span className="pipeline-arrow">→</span>
          <div className="pipeline-node">
            <span className="pipeline-node-title">4. Secure Dispatch</span>
            <span className="pipeline-node-sub">Zero-Trust Audit Log</span>
          </div>
        </div>
      </div>

      <div className="arch-grid">
        <div className="arch-card">
          <div className="arch-card-icon">
            <Cpu size={24} />
          </div>
          <h3>Multi-Tenant Isolation</h3>
          <p>
            Cryptographic tenant partitions ensure zero data leakage across isolated vector memory spaces with dedicated GPU virtualization.
          </p>
          <div className="arch-metrics">
            <span className="metric-label">Isolation Integrity</span>
            <span className="metric-value">99.999%</span>
          </div>
        </div>

        <div className="arch-card">
          <div className="arch-card-icon">
            <Zap size={24} />
          </div>
          <h3>Sub-Millisecond Routing</h3>
          <p>
            Optimized Redis caching layers and edge-proxied vector indexes guarantee sub-20ms roundtrip inference synthesis.
          </p>
          <div className="arch-metrics">
            <span className="metric-label">Average Latency</span>
            <span className="metric-value">14.2 ms</span>
          </div>
        </div>

        <div className="arch-card">
          <div className="arch-card-icon">
            <Shield size={24} />
          </div>
          <h3>Security Guardrails</h3>
          <p>
            Automated prompt injection defense, PII scrubbing filters, and policy enforcement run synchronously prior to token generation.
          </p>
          <div className="arch-metrics">
            <span className="metric-label">Threats Blocked</span>
            <span className="metric-value">1,492 / hr</span>
          </div>
        </div>
      </div>
    </div>
  );
};
