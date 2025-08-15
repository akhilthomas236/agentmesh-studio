"""
Core orchestration engine for AgentMesh
"""

from typing import Dict, List, Any, Optional
import asyncio
import logging
from datetime import datetime
from enum import Enum
import uuid

from .patterns import WorkflowPattern, SequentialPattern, RoundRobinPattern, GraphPattern, SwarmPattern
from .execution import WorkflowExecutor
from .state import WorkflowState, WorkflowStatus


logger = logging.getLogger(__name__)


class OrchestrationEngine:
    """
    Core orchestration engine that manages workflow execution,
    agent coordination, and pattern-based orchestration.
    """
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.workflows: Dict[str, WorkflowState] = {}
        self.executor = WorkflowExecutor(config)
        self.patterns = {
            'sequential': SequentialPattern(),
            'round_robin': RoundRobinPattern(),
            'graph': GraphPattern(),
            'swarm': SwarmPattern()
        }
        
    async def start_workflow(
        self, 
        workflow_config: Dict[str, Any],
        pattern: str = 'sequential'
    ) -> str:
        """Start a new workflow with the specified pattern."""
        workflow_id = str(uuid.uuid4())
        
        if pattern not in self.patterns:
            raise ValueError(f"Unknown pattern: {pattern}")
            
        workflow_state = WorkflowState(
            id=workflow_id,
            config=workflow_config,
            pattern=pattern,
            status=WorkflowStatus.RUNNING,
            created_at=datetime.utcnow()
        )
        
        self.workflows[workflow_id] = workflow_state
        
        # Start execution in background
        asyncio.create_task(self._execute_workflow(workflow_id))
        
        logger.info(f"Started workflow {workflow_id} with pattern {pattern}")
        return workflow_id
        
    async def _execute_workflow(self, workflow_id: str) -> None:
        """Execute a workflow using the specified pattern."""
        try:
            workflow_state = self.workflows[workflow_id]
            pattern = self.patterns[workflow_state.pattern]
            
            # Execute the workflow
            result = await pattern.execute(
                workflow_state.config,
                self.executor
            )
            
            # Update state
            workflow_state.status = WorkflowStatus.COMPLETED
            workflow_state.result = result
            workflow_state.completed_at = datetime.utcnow()
            
            logger.info(f"Workflow {workflow_id} completed successfully")
            
        except Exception as e:
            workflow_state = self.workflows[workflow_id]
            workflow_state.status = WorkflowStatus.FAILED
            workflow_state.error = str(e)
            workflow_state.completed_at = datetime.utcnow()
            
            logger.error(f"Workflow {workflow_id} failed: {e}")
            
    async def get_workflow_status(self, workflow_id: str) -> Optional[WorkflowState]:
        """Get the current status of a workflow."""
        return self.workflows.get(workflow_id)
        
    async def stop_workflow(self, workflow_id: str) -> bool:
        """Stop a running workflow."""
        workflow_state = self.workflows.get(workflow_id)
        if not workflow_state:
            return False
            
        if workflow_state.status == WorkflowStatus.RUNNING:
            workflow_state.status = WorkflowStatus.STOPPED
            workflow_state.completed_at = datetime.utcnow()
            logger.info(f"Stopped workflow {workflow_id}")
            return True
            
        return False
        
    async def list_workflows(self) -> List[WorkflowState]:
        """List all workflows."""
        return list(self.workflows.values())
