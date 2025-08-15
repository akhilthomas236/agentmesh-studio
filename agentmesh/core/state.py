"""
Workflow state management
"""

from typing import Dict, Any, Optional
from datetime import datetime
from enum import Enum
from dataclasses import dataclass


class WorkflowStatus(Enum):
    """Workflow execution status."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    STOPPED = "stopped"


@dataclass
class WorkflowState:
    """Represents the state of a workflow execution."""
    id: str
    config: Dict[str, Any]
    pattern: str
    status: WorkflowStatus
    created_at: datetime
    completed_at: Optional[datetime] = None
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert workflow state to dictionary."""
        return {
            'id': self.id,
            'config': self.config,
            'pattern': self.pattern,
            'status': self.status.value,
            'created_at': self.created_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
            'result': self.result,
            'error': self.error
        }
