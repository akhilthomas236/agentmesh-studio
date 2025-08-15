"""
FastAPI REST API for AgentMesh platform
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import asyncio
import yaml
import os
from datetime import datetime

from agentmesh.core.orchestrator import OrchestrationEngine
from agentmesh.core.state import WorkflowState, WorkflowStatus

app = FastAPI(
    title="AgentMesh Extended API",
    description="Multi-Agent Orchestration Platform with Business Scenarios",
    version="2.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global orchestration engine
orchestrator = None


# Pydantic models
class WorkflowStartRequest(BaseModel):
    workflow_name: str
    pattern: str = "sequential"
    config_override: Optional[Dict[str, Any]] = None


class WorkflowResponse(BaseModel):
    id: str
    name: str
    pattern: str
    status: str
    created_at: str
    completed_at: Optional[str] = None
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class WorkflowListResponse(BaseModel):
    workflows: List[WorkflowResponse]
    total: int


@app.on_event("startup")
async def startup_event():
    """Initialize the orchestration engine on startup."""
    global orchestrator
    
    config = {
        "default_model": os.getenv("DEFAULT_MODEL", "gpt-4"),
        "openai_api_key": os.getenv("OPENAI_API_KEY"),
        "timeout_seconds": int(os.getenv("TIMEOUT_SECONDS", "300")),
        "max_concurrent_workflows": int(os.getenv("MAX_CONCURRENT_WORKFLOWS", "50"))
    }
    
    orchestrator = OrchestrationEngine(config)


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "AgentMesh Extended API",
        "version": "2.0.0",
        "description": "Multi-Agent Orchestration Platform",
        "endpoints": {
            "workflows": "/workflows",
            "templates": "/templates",
            "health": "/health"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "active_workflows": len(orchestrator.workflows) if orchestrator else 0
    }


@app.get("/templates")
async def list_workflow_templates():
    """List available workflow templates."""
    templates = []
    workflows_dir = "workflows"
    
    if os.path.exists(workflows_dir):
        for category in os.listdir(workflows_dir):
            category_path = os.path.join(workflows_dir, category)
            if os.path.isdir(category_path):
                for template_file in os.listdir(category_path):
                    if template_file.endswith(".yaml"):
                        template_path = os.path.join(category_path, template_file)
                        try:
                            with open(template_path, 'r') as f:
                                template_config = yaml.safe_load(f)
                                templates.append({
                                    "name": template_config.get("name", template_file),
                                    "description": template_config.get("description", ""),
                                    "category": category,
                                    "filename": template_file,
                                    "pattern": template_config.get("pattern", "sequential")
                                })
                        except Exception as e:
                            print(f"Error loading template {template_path}: {e}")
    
    return {"templates": templates, "total": len(templates)}


@app.get("/templates/{category}/{template_name}")
async def get_workflow_template(category: str, template_name: str):
    """Get a specific workflow template."""
    template_path = os.path.join("workflows", category, f"{template_name}.yaml")
    
    if not os.path.exists(template_path):
        raise HTTPException(status_code=404, detail="Template not found")
    
    try:
        with open(template_path, 'r') as f:
            template_config = yaml.safe_load(f)
        return template_config
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading template: {e}")


@app.post("/workflows/start", response_model=Dict[str, str])
async def start_workflow(request: WorkflowStartRequest):
    """Start a new workflow execution."""
    if not orchestrator:
        raise HTTPException(status_code=500, detail="Orchestration engine not initialized")
    
    # Load workflow configuration
    if "/" in request.workflow_name:
        # Direct template path
        template_path = f"workflows/{request.workflow_name}.yaml"
    else:
        # Search for template
        template_path = None
        for category in ["cicd", "design", "development", "onboarding"]:
            potential_path = f"workflows/{category}/{request.workflow_name}.yaml"
            if os.path.exists(potential_path):
                template_path = potential_path
                break
        
        if not template_path:
            raise HTTPException(status_code=404, detail="Workflow template not found")
    
    if not os.path.exists(template_path):
        raise HTTPException(status_code=404, detail="Workflow template not found")
    
    try:
        with open(template_path, 'r') as f:
            workflow_config = yaml.safe_load(f)
        
        # Apply config overrides
        if request.config_override:
            workflow_config.update(request.config_override)
        
        workflow_id = await orchestrator.start_workflow(workflow_config, request.pattern)
        
        return {"workflow_id": workflow_id, "status": "started"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error starting workflow: {e}")


@app.get("/workflows", response_model=WorkflowListResponse)
async def list_workflows():
    """List all workflows."""
    if not orchestrator:
        raise HTTPException(status_code=500, detail="Orchestration engine not initialized")
    
    workflows = await orchestrator.list_workflows()
    workflow_responses = []
    
    for workflow in workflows:
        workflow_responses.append(WorkflowResponse(
            id=workflow.id,
            name=workflow.config.get("name", "Unknown"),
            pattern=workflow.pattern,
            status=workflow.status.value,
            created_at=workflow.created_at.isoformat(),
            completed_at=workflow.completed_at.isoformat() if workflow.completed_at else None,
            result=workflow.result,
            error=workflow.error
        ))
    
    return WorkflowListResponse(workflows=workflow_responses, total=len(workflow_responses))


@app.get("/workflows/{workflow_id}", response_model=WorkflowResponse)
async def get_workflow_status(workflow_id: str):
    """Get the status of a specific workflow."""
    if not orchestrator:
        raise HTTPException(status_code=500, detail="Orchestration engine not initialized")
    
    workflow = await orchestrator.get_workflow_status(workflow_id)
    
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    return WorkflowResponse(
        id=workflow.id,
        name=workflow.config.get("name", "Unknown"),
        pattern=workflow.pattern,
        status=workflow.status.value,
        created_at=workflow.created_at.isoformat(),
        completed_at=workflow.completed_at.isoformat() if workflow.completed_at else None,
        result=workflow.result,
        error=workflow.error
    )


@app.post("/workflows/{workflow_id}/stop")
async def stop_workflow(workflow_id: str):
    """Stop a running workflow."""
    if not orchestrator:
        raise HTTPException(status_code=500, detail="Orchestration engine not initialized")
    
    success = await orchestrator.stop_workflow(workflow_id)
    
    if not success:
        raise HTTPException(status_code=404, detail="Workflow not found or cannot be stopped")
    
    return {"message": "Workflow stopped successfully"}


@app.get("/workflows/{workflow_id}/logs")
async def get_workflow_logs(workflow_id: str):
    """Get logs for a specific workflow."""
    if not orchestrator:
        raise HTTPException(status_code=500, detail="Orchestration engine not initialized")
    
    workflow = await orchestrator.get_workflow_status(workflow_id)
    
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # In a real implementation, this would fetch actual logs
    return {
        "workflow_id": workflow_id,
        "logs": [
            {
                "timestamp": datetime.utcnow().isoformat(),
                "level": "INFO",
                "message": f"Workflow {workflow_id} execution log",
                "agent": "system"
            }
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
