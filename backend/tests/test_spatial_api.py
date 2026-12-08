import pytest
from fastapi.testclient import TestClient
from backend.main import app, init_db
from backend.database import fetch_chunks_for_tenant

client = TestClient(app)

def setup_module(module):
    init_db()

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["database"] == "connected"

def test_tenant_query_retrieval():
    response = client.post("/v1/retrieve", json={
        "tenant_id": "agentpress",
        "query": "deploy client savings workflow"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "agentpress"
    assert "synthesized_answer" in data
    assert len(data["citations"]) > 0
    assert 0.0 <= data["semantic_score"] <= 1.0

def test_tenant_isolation():
    # Query for agentpress
    resp_agent = client.post("/v1/retrieve", json={
        "tenant_id": "agentpress",
        "query": "Vector Knowledge Index"
    })
    assert resp_agent.status_code == 200
    data_agent = resp_agent.json()
    for cite in data_agent["citations"]:
        # Verify citations pertain to agentpress chunks, not irukadark edge grid
        assert "Irukadark" not in cite["content"]

    # Query for irukadark
    resp_iruka = client.post("/v1/retrieve", json={
        "tenant_id": "irukadark",
        "query": "low-latency grid"
    })
    assert resp_iruka.status_code == 200
    data_iruka = resp_iruka.json()
    assert data_iruka["resolved_tenant"] == "irukadark"
    assert len(data_iruka["citations"]) > 0

def test_pydantic_validation_error():
    # Missing query should fail validation (HTTP 422)
    response = client.post("/v1/retrieve", json={
        "tenant_id": "agentpress"
    })
    assert response.status_code == 422

def test_tenant_auto_fallback():
    # If tenant_id is omitted or empty, defaults to agentpress
    response = client.post("/v1/retrieve", json={
        "query": "latency guardrails"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "agentpress"

def test_vague_query_rewrite_retry_and_tenant_isolation():
    # Send a vague/indirect query that initial scoring (<0.25) will fail, triggering rewrite retry
    response = client.post("/v1/retrieve", json={
        "tenant_id": "agentpress",
        "query": "vague_indirect_test_query_xyz"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "agentpress"
    assert data["query_rewritten"] is True
    assert data["rewritten_query"] is not None
    assert len(data["citations"]) > 0
    
    # Verify strict tenant_id isolation (no cross-tenant leakage)
    for cite in data["citations"]:
        assert "Irukadark" not in cite["content"]
        assert "Timple" not in cite["content"]

def test_vague_query_rewrite_retry_timple_ai():
    # Send vague query for timple_ai to verify query rewrite retry and recovery with tenant isolation
    response = client.post("/v1/retrieve", json={
        "tenant_id": "timple_ai",
        "query": "completely_obscure_query_999"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "timple_ai"
    assert data["query_rewritten"] is True
    assert data["rewritten_query"] is not None
    assert len(data["citations"]) > 0
    for cite in data["citations"]:
        assert "Agentpress" not in cite["content"]
        assert "Irukadark" not in cite["content"]


