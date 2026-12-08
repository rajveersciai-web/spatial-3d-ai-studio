import sqlite3
import json
import os
from typing import List, Dict, Any, Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "spatial_studio.db")

def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tenant_id TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT,
            metadata TEXT
        )
    """)
    conn.commit()
    
    # Check if empty, seed default enterprise chunks
    cursor.execute("SELECT COUNT(*) as count FROM knowledge_chunks")
    row = cursor.fetchone()
    if row and row["count"] == 0:
        seed_chunks = [
            (
                "agentpress",
                "Vector Knowledge Index v4",
                "Primary embedding space for tenant telemetry, autonomous agent orchestration, and behavioral analytics across distributed nodes.",
                json.dumps([0.15, 0.88, 0.32, 0.74]),
                json.dumps({"category": "telemetry", "version": "4.2"})
            ),
            (
                "agentpress",
                "SLA & Latency Guardrails",
                "Optimized inference routing protocols maintaining sub-20ms response targets for high-frequency micro-task executions.",
                json.dumps([0.22, 0.79, 0.41, 0.68]),
                json.dumps({"category": "performance", "sla_ms": 20})
            ),
            (
                "agentpress",
                "Multi-Tenant Isolation Protocol",
                "Secure memory partitioning ensuring zero cross-contamination across distributed clusters using cryptographic tenant token validation.",
                json.dumps([0.18, 0.85, 0.35, 0.71]),
                json.dumps({"category": "security", "encryption": "AES-256"})
            ),
            (
                "timple_ai",
                "Timple Neural Synthesizer",
                "Advanced spatial AI agent framework for predictive workflow automation and real-time visualization dashboards.",
                json.dumps([0.31, 0.62, 0.84, 0.45]),
                json.dumps({"category": "ai_core", "framework": "Timple-v3"})
            ),
            (
                "timple_ai",
                "Enterprise Resource Optimization",
                "Dynamic resource allocation engine reducing compute overhead by 42% through intelligent token caching and lazy tensor loading.",
                json.dumps([0.28, 0.65, 0.81, 0.49]),
                json.dumps({"category": "optimization", "savings_pct": 42})
            ),
            (
                "irukadark",
                "Irukadark Low-Latency Grid",
                "Ultra-fast edge computing mesh engineered to achieve sub-100ms micro-task execution across distributed geographic zones.",
                json.dumps([0.76, 0.21, 0.55, 0.90]),
                json.dumps({"category": "edge", "latency_target_ms": 100})
            ),
            (
                "nuel",
                "Nuel Supply Chain Core",
                "Comprehensive 6-core enterprise inventory and automated logistics tracking system with predictive demand forecasting.",
                json.dumps([0.45, 0.50, 0.65, 0.55]),
                json.dumps({"category": "logistics", "modules": 6})
            ),
            (
                "spatial_demo",
                "Spatial 3D Studio Architecture",
                "Immersive Three.js rendering pipeline coupled with Gemini semantic intent extraction and real-time telemetry streaming.",
                json.dumps([0.50, 0.50, 0.50, 0.50]),
                json.dumps({"category": "rendering", "engine": "Three.js"})
            )
        ]
        
        cursor.executemany("""
            INSERT INTO knowledge_chunks (tenant_id, title, content, embedding, metadata)
            VALUES (?, ?, ?, ?, ?)
        """, seed_chunks)
        conn.commit()
    conn.close()

def fetch_chunks_for_tenant(tenant_id: str) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    # Enforce strict row-level tenant isolation: WHERE tenant_id = ?
    cursor.execute("""
        SELECT id, tenant_id, title, content, embedding, metadata
        FROM knowledge_chunks
        WHERE tenant_id = ?
    """, (tenant_id.lower().strip(),))
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    for r in rows:
        emb = []
        try:
            if r["embedding"]:
                emb = json.loads(r["embedding"])
        except Exception:
            emb = []
            
        meta = {}
        try:
            if r["metadata"]:
                meta = json.loads(r["metadata"])
        except Exception:
            meta = {}
            
        results.append({
            "chunk_id": r["id"],
            "tenant_id": r["tenant_id"],
            "title": r["title"],
            "content": r["content"],
            "embedding": emb,
            "metadata": meta
        })
    return results
