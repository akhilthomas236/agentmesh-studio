# AgentMesh CLI Interface Examples

## Overview

The AgentMesh platform provides a comprehensive CLI interface for managing workflows, templates, and the API server. This document shows practical examples of using the CLI with the CI/CD pipeline.

## CLI Command Examples

### 📋 Template Management

#### List All Templates
```bash
$ agentmesh template list
Templates:
Name                      Category     Pattern     Description
------------------------- ------------ ----------- ------------------------------------------
full_pipeline             cicd         sequential  Complete CI/CD workflow
ui_review                 design       graph       Design review with stakeholders
full_stack                development  sequential  End-to-end development process
new_developer             onboarding   round_robin Employee onboarding workflow

Total: 4 templates
```

#### Show Template Details
```bash
$ agentmesh template show full_pipeline --category cicd
# Displays the complete YAML configuration for the CI/CD pipeline
```

#### Filter Templates by Category
```bash
$ agentmesh template list --category cicd
Templates:
Name                      Category     Pattern     Description
------------------------- ------------ ----------- ------------------------------------------
full_pipeline             cicd         sequential  Complete CI/CD workflow

Total: 1 templates
```

### 🔄 Workflow Management

#### Start CI/CD Pipeline
```bash
$ agentmesh workflow start full_pipeline
✅ Workflow started successfully
Workflow ID: cicd-20250815-082001
Status: running
Pattern: sequential
Agents: 6
```

#### Start with Custom Pattern
```bash
$ agentmesh workflow start full_pipeline --pattern sequential
✅ Workflow started with sequential pattern
```

#### Check Workflow Status
```bash
$ agentmesh workflow status cicd-20250815-082001
{
  "id": "cicd-20250815-082001",
  "name": "Full CI/CD Pipeline",
  "pattern": "sequential", 
  "status": "running",
  "created_at": "2025-08-15T08:20:01Z",
  "progress": {
    "completed_agents": 4,
    "total_agents": 6,
    "current_agent": "performance_tester"
  }
}
```

#### List All Workflows
```bash
$ agentmesh workflow list
ID                        Name                   Pattern      Status     Created
------------------------- ---------------------- ------------ ---------- -------------------
cicd-20250815-082001      Full CI/CD Pipeline    sequential   running    2025-08-15 08:20:01
design-review-456         UI/UX Design Review    graph        completed  2025-08-15 07:15:30

Total: 2 workflows
```

#### View Workflow Logs
```bash
$ agentmesh workflow logs cicd-20250815-082001
[2025-08-15 08:20:01] INFO: Workflow started: Full CI/CD Pipeline
[2025-08-15 08:20:02] INFO: Agent 'source_analyzer' started
[2025-08-15 08:20:05] INFO: Agent 'source_analyzer' completed - Quality score: 8.5/10
[2025-08-15 08:20:06] INFO: Agent 'build_manager' started
[2025-08-15 08:20:12] INFO: Agent 'build_manager' completed - Build successful
[2025-08-15 08:20:13] INFO: Agent 'test_orchestrator' started
```

#### Follow Logs in Real-time
```bash
$ agentmesh workflow logs cicd-20250815-082001 --follow
# Streams logs as they are generated
```

#### Stop Running Workflow
```bash
$ agentmesh workflow stop cicd-20250815-082001
✅ Workflow stopped successfully
```

### 🚀 Server Management

#### Start API Server
```bash
$ agentmesh server
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

#### Start with Custom Configuration
```bash
$ agentmesh server --host 0.0.0.0 --port 8000 --dev
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345]
```

## Output Formats

### JSON Output
```bash
$ agentmesh workflow list --output json
[
  {
    "id": "cicd-20250815-082001",
    "name": "Full CI/CD Pipeline",
    "status": "running",
    "created_at": "2025-08-15T08:20:01Z"
  }
]
```

### YAML Output
```bash
$ agentmesh template show full_pipeline --output yaml
name: Full CI/CD Pipeline
description: Complete CI/CD workflow
pattern: sequential
agents:
  - name: source_analyzer
    role: Code Quality Analyst
```

### Table Output (Default)
```bash
$ agentmesh workflow list --output table
# Shows formatted table (default format)
```

## Complete CI/CD Workflow Example

Here's a complete example of running the CI/CD pipeline using the CLI:

```bash
# 1. List available templates
$ agentmesh template list --category cicd

# 2. Review the CI/CD template
$ agentmesh template show full_pipeline

# 3. Start the CI/CD pipeline
$ agentmesh workflow start full_pipeline
# Output: Workflow ID: cicd-20250815-082001

# 4. Monitor progress
$ agentmesh workflow status cicd-20250815-082001

# 5. Watch logs in real-time
$ agentmesh workflow logs cicd-20250815-082001 --follow

# 6. List all workflows to see completion
$ agentmesh workflow list
```

## API Integration

### Start API Server
```bash
$ agentmesh server --port 8000 &
```

### Use with curl
```bash
# List templates
curl http://localhost:8000/templates

# Start CI/CD workflow
curl -X POST "http://localhost:8000/workflows/start" \
  -H "Content-Type: application/json" \
  -d '{"workflow_name": "full_pipeline", "pattern": "sequential"}'

# Check workflow status
curl "http://localhost:8000/workflows/cicd-20250815-082001"

# Stop workflow
curl -X POST "http://localhost:8000/workflows/cicd-20250815-082001/stop"
```

## Configuration

### Environment Setup
```bash
# Copy environment template
cp .env.example .env

# Edit with your settings
# OPENAI_API_KEY=your_key_here
# DEFAULT_MODEL=gpt-4
# TIMEOUT_SECONDS=300
```

### Custom Configuration File
```bash
# Use custom config
agentmesh workflow start full_pipeline --config /path/to/custom.yaml
```

## Advanced Usage

### Scripting with CLI
```bash
#!/bin/bash
# Start CI/CD pipeline and wait for completion

# Start workflow
WORKFLOW_ID=$(agentmesh workflow start full_pipeline --output json | jq -r '.workflow_id')

# Monitor until completion
while true; do
  STATUS=$(agentmesh workflow status $WORKFLOW_ID --output json | jq -r '.status')
  if [ "$STATUS" = "completed" ] || [ "$STATUS" = "failed" ]; then
    break
  fi
  echo "Workflow $WORKFLOW_ID status: $STATUS"
  sleep 10
done

echo "Final status: $STATUS"
```

### Batch Operations
```bash
# Start multiple workflows
for template in full_pipeline ui_review full_stack; do
  agentmesh workflow start $template
done

# Stop all running workflows
agentmesh workflow list --output json | jq -r '.[] | select(.status=="running") | .id' | \
while read id; do
  agentmesh workflow stop $id
done
```

## Help and Documentation

### Get Help
```bash
# General help
agentmesh --help

# Command-specific help
agentmesh template --help
agentmesh workflow --help
agentmesh server --help

# Subcommand help
agentmesh workflow start --help
```

### Version Information
```bash
$ agentmesh --version
AgentMesh Extended 2.0.0
```

## Troubleshooting

### Common Issues

1. **Module not found**: Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

2. **Permission denied**: Check file permissions
   ```bash
   chmod +x agentmesh
   ```

3. **API key errors**: Configure environment
   ```bash
   export OPENAI_API_KEY=your_key_here
   ```

4. **Timeout errors**: Increase timeout
   ```bash
   export TIMEOUT_SECONDS=600
   ```

### Debug Mode
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
agentmesh workflow start full_pipeline
```

## Best Practices

1. **Use JSON output for scripting**: `--output json`
2. **Monitor long-running workflows**: `--follow` flag for logs
3. **Set appropriate timeouts**: Configure `TIMEOUT_SECONDS`
4. **Use environment files**: Store configuration in `.env`
5. **Check status regularly**: Monitor workflow progress
6. **Clean up**: Stop unnecessary workflows to save resources

## Summary

The AgentMesh CLI provides a powerful interface for:
- ✅ Managing workflow templates
- ✅ Starting and monitoring workflows
- ✅ Viewing real-time logs
- ✅ Controlling the API server
- ✅ Integrating with scripts and automation

The CLI makes it easy to run the CI/CD pipeline and other workflows from the command line, with flexible output formats and comprehensive monitoring capabilities.
