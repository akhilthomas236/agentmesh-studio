"""
Test suite for AgentMesh Extended
"""

import pytest
import asyncio
import os
import tempfile
import yaml
from datetime import datetime

from agentmesh.core.orchestrator import OrchestrationEngine
from agentmesh.core.state import WorkflowStatus
from agentmesh.core.patterns import SequentialPattern, RoundRobinPattern


class TestOrchestrationEngine:
    """Test the core orchestration engine."""
    
    @pytest.fixture
    def config(self):
        """Test configuration."""
        return {
            "default_model": "gpt-4",
            "openai_api_key": "test-key",
            "timeout_seconds": 300
        }
    
    @pytest.fixture
    def orchestrator(self, config):
        """Create orchestrator instance."""
        return OrchestrationEngine(config)
    
    def test_orchestrator_initialization(self, orchestrator):
        """Test orchestrator initializes correctly."""
        assert orchestrator is not None
        assert len(orchestrator.patterns) == 4
        assert 'sequential' in orchestrator.patterns
        assert 'round_robin' in orchestrator.patterns
        assert 'graph' in orchestrator.patterns
        assert 'swarm' in orchestrator.patterns
    
    @pytest.mark.asyncio
    async def test_start_workflow(self, orchestrator):
        """Test starting a workflow."""
        workflow_config = {
            "name": "Test Workflow",
            "agents": [
                {
                    "name": "test_agent",
                    "type": "assistant",
                    "task": "Test task"
                }
            ]
        }
        
        workflow_id = await orchestrator.start_workflow(workflow_config, "sequential")
        
        assert workflow_id is not None
        assert workflow_id in orchestrator.workflows
        
        workflow = orchestrator.workflows[workflow_id]
        assert workflow.status == WorkflowStatus.RUNNING
        assert workflow.pattern == "sequential"
    
    @pytest.mark.asyncio
    async def test_get_workflow_status(self, orchestrator):
        """Test getting workflow status."""
        workflow_config = {
            "name": "Test Workflow",
            "agents": []
        }
        
        workflow_id = await orchestrator.start_workflow(workflow_config)
        status = await orchestrator.get_workflow_status(workflow_id)
        
        assert status is not None
        assert status.id == workflow_id
    
    @pytest.mark.asyncio
    async def test_stop_workflow(self, orchestrator):
        """Test stopping a workflow."""
        workflow_config = {
            "name": "Test Workflow",
            "agents": []
        }
        
        workflow_id = await orchestrator.start_workflow(workflow_config)
        success = await orchestrator.stop_workflow(workflow_id)
        
        assert success is True
        
        workflow = orchestrator.workflows[workflow_id]
        assert workflow.status == WorkflowStatus.STOPPED


class TestWorkflowPatterns:
    """Test workflow execution patterns."""
    
    @pytest.fixture
    def mock_executor(self):
        """Mock executor for testing."""
        class MockExecutor:
            async def execute_agent(self, config):
                return {
                    "agent_name": config.get("name"),
                    "status": "success",
                    "outputs": {"result": f"Output from {config.get('name')}"}
                }
        return MockExecutor()
    
    @pytest.mark.asyncio
    async def test_sequential_pattern(self, mock_executor):
        """Test sequential execution pattern."""
        pattern = SequentialPattern()
        config = {
            "agents": [
                {"name": "agent1", "task": "task1"},
                {"name": "agent2", "task": "task2"}
            ]
        }
        
        result = await pattern.execute(config, mock_executor)
        
        assert result["pattern"] == "sequential"
        assert len(result["results"]) == 2
        assert result["results"][0]["agent_name"] == "agent1"
        assert result["results"][1]["agent_name"] == "agent2"
    
    @pytest.mark.asyncio
    async def test_round_robin_pattern(self, mock_executor):
        """Test round-robin execution pattern."""
        pattern = RoundRobinPattern()
        config = {
            "agents": [
                {"name": "agent1", "task": "task1"},
                {"name": "agent2", "task": "task2"}
            ],
            "max_rounds": 2
        }
        
        result = await pattern.execute(config, mock_executor)
        
        assert result["pattern"] == "round_robin"
        assert len(result["rounds"]) == 2
        assert len(result["rounds"][0]["results"]) == 2


class TestWorkflowTemplates:
    """Test workflow template loading and validation."""
    
    def test_load_cicd_template(self):
        """Test loading CI/CD workflow template."""
        template_path = "workflows/cicd/full_pipeline.yaml"
        
        if os.path.exists(template_path):
            with open(template_path, 'r') as f:
                config = yaml.safe_load(f)
            
            assert config["name"] == "Full CI/CD Pipeline"
            assert config["pattern"] == "sequential"
            assert "agents" in config
            assert len(config["agents"]) > 0
    
    def test_load_design_template(self):
        """Test loading design review template."""
        template_path = "workflows/design/ui_review.yaml"
        
        if os.path.exists(template_path):
            with open(template_path, 'r') as f:
                config = yaml.safe_load(f)
            
            assert config["name"] == "UI/UX Design Review Process"
            assert config["pattern"] == "graph"
            assert "nodes" in config
            assert "edges" in config
    
    def test_load_development_template(self):
        """Test loading development workflow template."""
        template_path = "workflows/development/full_stack.yaml"
        
        if os.path.exists(template_path):
            with open(template_path, 'r') as f:
                config = yaml.safe_load(f)
            
            assert config["name"] == "Full Stack Development Workflow"
            assert config["pattern"] == "sequential"
            assert "agents" in config
    
    def test_load_onboarding_template(self):
        """Test loading onboarding workflow template."""
        template_path = "workflows/onboarding/new_developer.yaml"
        
        if os.path.exists(template_path):
            with open(template_path, 'r') as f:
                config = yaml.safe_load(f)
            
            assert config["name"] == "New Developer Onboarding"
            assert config["pattern"] == "round_robin"
            assert "agents" in config


if __name__ == "__main__":
    pytest.main([__file__])
