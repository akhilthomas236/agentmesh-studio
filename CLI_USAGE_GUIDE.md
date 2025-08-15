
# AgentMesh Studio CLI Usage Guide

## Installation
```bash
# Install from project directory
pip install -e .

# Or install from PyPI (when available)
pip install agentmesh-studio
```

## Basic Commands

### Template Management
```bash
# List all templates
agentmesh template list

# Filter by category
agentmesh template list --category cicd

# Show template details
agentmesh template show full_pipeline --category cicd

# Output in different formats
agentmesh template list --output json
agentmesh template list --output yaml
```

### Workflow Management
```bash
# Start a workflow
agentmesh workflow start full_pipeline

# Start with custom pattern
agentmesh workflow start full_pipeline --pattern sequential

# Start with custom config
agentmesh workflow start full_pipeline --config /path/to/config.yaml

# Check workflow status
agentmesh workflow status <workflow-id>

# List all workflows
agentmesh workflow list

# View workflow logs
agentmesh workflow logs <workflow-id>

# Follow logs in real-time
agentmesh workflow logs <workflow-id> --follow

# Stop a running workflow
agentmesh workflow stop <workflow-id>
```

### Server Management
```bash
# Start API server
agentmesh server

# Start with custom settings
agentmesh server --host 0.0.0.0 --port 8000

# Start in development mode
agentmesh server --dev

# Start with specific configuration
agentmesh server --config /path/to/config.yaml
```

## Configuration

### Environment Variables
Set these in your `.env` file:
```bash
OPENAI_API_KEY=your_openai_key
DEFAULT_MODEL=gpt-4
TIMEOUT_SECONDS=300
LOG_LEVEL=INFO
```

### Output Formats
- `--output table` (default): Human-readable table
- `--output json`: Machine-readable JSON
- `--output yaml`: YAML format

## Examples

### Complete CI/CD Workflow
```bash
# 1. List available templates
agentmesh template list --category cicd

# 2. Show template details
agentmesh template show full_pipeline

# 3. Start the workflow
agentmesh workflow start full_pipeline

# 4. Monitor progress
agentmesh workflow status <workflow-id>

# 5. View logs
agentmesh workflow logs <workflow-id> --follow
```

### API Integration
```bash
# Start API server
agentmesh server --port 8000 &

# Use curl to interact with API
curl -X POST "http://localhost:8000/workflows/start" \
  -H "Content-Type: application/json" \
  -d '{"workflow_name": "full_pipeline", "pattern": "sequential"}'

# Check status via API
curl "http://localhost:8000/workflows/<workflow-id>"
```

## Tips & Best Practices

1. **Environment Setup**: Always set up your `.env` file with API keys
2. **Template Exploration**: Use `template show` to understand workflow structure
3. **Monitoring**: Use `--follow` flag for real-time log monitoring
4. **Output Formats**: Use `--output json` for scripting and automation
5. **Development**: Use `--dev` flag when developing and testing workflows
6. **Help**: Use `--help` with any command for detailed information

## Troubleshooting

### Common Issues
- **Module not found**: Install with `pip install -e .`
- **Permission denied**: Check file permissions
- **API key errors**: Verify `.env` configuration
- **Timeout errors**: Increase `TIMEOUT_SECONDS` value

### Getting Help
```bash
agentmesh --help
agentmesh template --help
agentmesh workflow --help
agentmesh server --help
```
