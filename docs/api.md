# AgentMesh Extended API Documentation

## Overview

The AgentMesh Extended API provides RESTful endpoints for managing multi-agent workflows and orchestration patterns. The API supports four main orchestration patterns: Sequential, Round-Robin, Graph-based, and Swarm coordination.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, the API operates without authentication in development mode. For production deployments, JWT-based authentication should be implemented.

## Endpoints

### Health Check

#### GET /health

Check the health status of the API server.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "active_workflows": 5
}
```

### Templates

#### GET /templates

List all available workflow templates.

**Response:**
```json
{
  "templates": [
    {
      "name": "Full CI/CD Pipeline",
      "description": "Complete CI/CD workflow with build, test, security scan, and deployment",
      "category": "cicd",
      "filename": "full_pipeline",
      "pattern": "sequential"
    }
  ],
  "total": 1
}
```

#### GET /templates/{category}/{template_name}

Get a specific workflow template configuration.

**Parameters:**
- `category` (string): Template category (cicd, design, development, onboarding)
- `template_name` (string): Template filename without extension

**Response:**
```json
{
  "name": "Full CI/CD Pipeline",
  "description": "Complete CI/CD workflow...",
  "pattern": "sequential",
  "agents": [...],
  "config": {...}
}
```

### Workflows

#### POST /workflows/start

Start a new workflow execution.

**Request Body:**
```json
{
  "workflow_name": "full_pipeline",
  "pattern": "sequential",
  "config_override": {
    "custom_parameter": "value"
  }
}
```

**Response:**
```json
{
  "workflow_id": "uuid-string",
  "status": "started"
}
```

#### GET /workflows

List all workflows.

**Response:**
```json
{
  "workflows": [
    {
      "id": "workflow-uuid",
      "name": "Full CI/CD Pipeline",
      "pattern": "sequential",
      "status": "running",
      "created_at": "2024-01-15T10:30:00Z",
      "completed_at": null,
      "result": null,
      "error": null
    }
  ],
  "total": 1
}
```

#### GET /workflows/{workflow_id}

Get the status of a specific workflow.

**Response:**
```json
{
  "id": "workflow-uuid",
  "name": "Full CI/CD Pipeline",
  "pattern": "sequential",
  "status": "completed",
  "created_at": "2024-01-15T10:30:00Z",
  "completed_at": "2024-01-15T10:45:00Z",
  "result": {
    "pattern": "sequential",
    "results": [...],
    "final_context": {...}
  },
  "error": null
}
```

#### POST /workflows/{workflow_id}/stop

Stop a running workflow.

**Response:**
```json
{
  "message": "Workflow stopped successfully"
}
```

#### GET /workflows/{workflow_id}/logs

Get logs for a specific workflow.

**Query Parameters:**
- `agent` (optional): Filter logs by agent name

**Response:**
```json
{
  "workflow_id": "workflow-uuid",
  "logs": [
    {
      "timestamp": "2024-01-15T10:30:00Z",
      "level": "INFO",
      "message": "Workflow started",
      "agent": "system"
    }
  ]
}
```

## Status Codes

- `200 OK`: Request successful
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid request parameters
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## Error Response Format

```json
{
  "detail": "Error message description"
}
```

## Workflow Status Values

- `pending`: Workflow is queued for execution
- `running`: Workflow is currently executing
- `completed`: Workflow completed successfully
- `failed`: Workflow execution failed
- `stopped`: Workflow was manually stopped

## Examples

### Starting a CI/CD Pipeline

```bash
curl -X POST "http://localhost:8000/workflows/start" \
  -H "Content-Type: application/json" \
  -d '{
    "workflow_name": "full_pipeline",
    "pattern": "sequential"
  }'
```

### Checking Workflow Status

```bash
curl "http://localhost:8000/workflows/{workflow_id}"
```

### Listing All Templates

```bash
curl "http://localhost:8000/templates"
```
