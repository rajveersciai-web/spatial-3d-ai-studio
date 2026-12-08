import pytest
from fastapi.testclient import TestClient
from backend.main import app, init_db

client = TestClient(app)

def setup_module(module):
    init_db()

def test_vague_query_rewrite_retry_and_tenant_isolation_root():
    # Verify that a vague/indirect query triggers the 1-step rewrite retry and recovers a grounded match while preserving strict tenant_id isolation
    response = client.post("/v1/retrieve", json={
        "tenant_id": "agentpress",
        "query": "vague_indirect_indirect_intent_xyz"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["resolved_tenant"] == "agentpress"
    assert data["query_rewritten"] is True
    assert data["rewritten_query"] is not None
    assert len(data["citations"]) > 0

    # Ensure strict tenant isolation (no cross-tenant chunks from other tenants)
    for cite in data["citations"]:
        assert "Irukadark" not in cite["content"]
        assert "Timple" not in cite["content"]
