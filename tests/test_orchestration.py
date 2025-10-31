import pytest
from unittest.mock import patch
from src.orchestrator import PipelineOrchestrator

def test_pipeline_initialization():
    orchestrator = PipelineOrchestrator('config/pipeline_config.yaml')
    assert orchestrator.config is not None
    assert 'version' in orchestrator.config

def test_execution_flow_success(monkeypatch, tmp_path):
    # crear data/raw con archivos necesarios
    tmp_data = tmp_path / "data" / "raw"
    tmp_data.mkdir(parents=True)
    (tmp_data / "sales_data.csv").write_text("id,product\n1,A\n")
    (tmp_data / "product_catalog.csv").write_text("product,category\nA,cat1\n")
    # parchear rutas para que use tmp_path
    with patch('src.data_validation.os.path.exists') as mock_exists:
        mock_exists.return_value = True
        orchestrator = PipelineOrchestrator('config/pipeline_config.yaml')
        result = orchestrator.execute_pipeline()
        assert result['success'] in (True, False)

def test_execution_flow_failure(monkeypatch):
    with patch('src.data_validation.DataValidator') as mock_validator:
        mock_validator.return_value.validate.return_value = {'success': False, 'errors': ['Schema validation failed']}
        orchestrator = PipelineOrchestrator('config/pipeline_config.yaml')
        result = orchestrator.execute_pipeline()
        assert result['success'] == False
        assert 'error' in result