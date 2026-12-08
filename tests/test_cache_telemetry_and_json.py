import pytest
from fastapi.testclient import TestClient
from backend.main import app, init_db, TenantQueryResponse

client = TestClient(app)

def setup_module(module):
    init_db()

def test_cache_hit_token_telemetry():
    payload = {
        "tenant_id": "agentpress",
        "query": "vector knowledge index telemetry"
    }

    # First request: populates cache (cache miss or partial hit)
    resp1 = client.post("/v1/retrieve", json=payload)
    assert resp1.status_code == 200
    data1 = resp1.json()

    # Second request: should hit cache
    resp2 = client.post("/v1/retrieve", json=payload)
    assert resp2.status_code == 200
    data2 = resp2.json()

    assert data2["cache_hit"] is True
    assert isinstance(data2["tokens_saved_estimate"], int)
    assert data2["tokens_saved_estimate"] > 0
    assert "audit_trace" in data2
    assert data2["audit_trace"]["cache_hit"] is True
    assert data2["audit_trace"]["tokens_saved_estimate"] == data2["tokens_saved_estimate"]

def test_structured_json_output_enforcement():
    payload = {
        "tenant_id": "timple_ai",
        "query": "enterprise resource optimization"
    }
    response = client.post("/v1/retrieve", json=payload)
    assert response.status_code == 200
    data = response.json()

    # Enforce strict Pydantic schema validation contract
    validated_response = TenantQueryResponse.model_validate(data)
    assert validated_response.resolved_tenant == "timple_ai"
    assert isinstance(validated_response.answer, str)
    assert len(validated_response.answer) > 0
    assert isinstance(validated_response.synthesized_answer, str)
    assert isinstance(validated_response.citations, list)
    assert 0.0 <= validated_response.confidence_score <= 1.0
    assert 0.0 <= validated_response.semantic_score <= 1.0
    assert isinstance(validated_response.query_rewritten, bool)
    assert isinstance(validated_response.cache_hit, bool)
    assert isinstance(validated_response.tokens_saved_estimate, int)
    assert isinstance(validated_response.audit_trace, dict)
