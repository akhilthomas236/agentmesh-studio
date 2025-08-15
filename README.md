# AgentMesh Studio

A production-ready multi-agent orchestration platform built on Microsoft AutoGen, featuring specialized workflows for business scenarios including CI/CD, design, development, and employee onboarding.

## Features

- **Multi-Pattern Orchestration**: Sequential, Round-Robin, Graph-based, and Swarm coordination
- **Business-Ready Templates**: Pre-configured workflows for common enterprise scenarios
- **REST API**: Comprehensive API for workflow management and execution
- **CLI Interface**: Command-line tools for workflow management
- **Enterprise-Grade**: Monitoring, security, and scalability built-in

## Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Configuration

1. Copy the environment template:
```bash
cp .env.example .env
```

2. Configure your environment variables:
```env
# LLM Configuration
OPENAI_API_KEY=your_openai_key
AZURE_OPENAI_API_KEY=your_azure_key
AZURE_OPENAI_ENDPOINT=your_azure_endpoint

# Database
DATABASE_URL=postgresql://user:pass@localhost/agentmesh_studio
REDIS_URL=redis://localhost:6379

# Security
SECRET_KEY=your_secret_key
```

### Running the Application

#### Development Server
```bash
python -m agentmesh.cli server --dev
```

#### Production Server
```bash
python -m agentmesh.cli server --host 0.0.0.0 --port 8000
```

## Usage Examples

### CI/CD Workflow
```bash
# Start a CI/CD workflow
agentmesh workflow start cicd --config workflows/cicd/full_pipeline.yaml

# Monitor workflow progress
agentmesh workflow status <workflow_id>
```

### Design Review Workflow
```bash
# Start design review process
agentmesh workflow start design --config workflows/design/ui_review.yaml

# View design feedback
agentmesh workflow logs <workflow_id> --agent design_reviewer
```

### Employee Onboarding
```bash
# Start onboarding workflow
agentmesh workflow start onboarding --config workflows/onboarding/new_developer.yaml
```

## Project Structure

```
agentmesh/
├── core/                    # Core orchestration engine
├── agents/                  # Agent implementations
├── workflows/              # Workflow templates
├── api/                    # REST API
├── cli/                    # Command-line interface
├── monitoring/             # Metrics and logging
└── config/                 # Configuration management
```

## Documentation

- [API Documentation](docs/api.md)
- [Workflow Configuration](docs/workflows.md)
- [Agent Development](docs/agents.md)
- [Deployment Guide](docs/deployment.md)

## License

MIT License - see [LICENSE](LICENSE) file for details.
