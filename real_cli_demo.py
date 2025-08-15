#!/usr/bin/env python3
"""
Real CLI Integration Example

This script demonstrates actual CLI usage with the AgentMesh platform.
It will try to use the real CLI when available, otherwise show simulated examples.
"""

import subprocess
import os
import sys
import json
import asyncio
from datetime import datetime


def check_cli_available():
    """Check if AgentMesh CLI is available."""
    try:
        result = subprocess.run(['agentmesh', '--version'], 
                              capture_output=True, text=True, timeout=5)
        return result.returncode == 0
    except:
        return False


def run_real_cli_command(command):
    """Run actual CLI command."""
    try:
        print(f"$ {command}")
        result = subprocess.run(command.split(), 
                              capture_output=True, text=True, timeout=30)
        
        if result.stdout:
            print(result.stdout)
        if result.stderr and result.returncode != 0:
            print(f"Error: {result.stderr}")
        
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print("Command timed out")
        return False
    except Exception as e:
        print(f"Error executing command: {e}")
        return False


async def demo_real_cli():
    """Demonstrate real CLI usage."""
    print("🎯 Real AgentMesh CLI Demo")
    print("=" * 50)
    
    cli_available = check_cli_available()
    
    if not cli_available:
        print("⚠️  AgentMesh CLI not found. Installing...")
        print("Run: pip install -e . (from project root)")
        print("\nSimulating CLI commands instead:\n")
        await demo_simulated_cli()
        return
    
    print("✅ AgentMesh CLI found! Running real commands:\n")
    
    # Real CLI commands
    commands = [
        "agentmesh --version",
        "agentmesh template list",
        "agentmesh template show full_pipeline --category cicd",
    ]
    
    for command in commands:
        print(f"Running: {command}")
        success = run_real_cli_command(command)
        if not success:
            print("❌ Command failed")
        print("-" * 40)
        await asyncio.sleep(1)


async def demo_simulated_cli():
    """Show simulated CLI usage when real CLI is not available."""
    print("🎭 Simulated CLI Usage")
    print("=" * 40)
    
    # Simulate commands with expected outputs
    simulations = [
        {
            "command": "agentmesh template list",
            "output": """Templates:
Name                         Category    Pattern     Description
---------------------------  ----------  ----------  ------------------------------------
Full CI/CD Pipeline          cicd        sequential  Complete CI/CD workflow
UI/UX Design Review Process  design      graph       Design review with stakeholders  
Full Stack Development       development sequential  End-to-end development process
New Developer Onboarding     onboarding  round_robin Employee onboarding workflow

Total: 4 templates"""
        },
        {
            "command": "agentmesh workflow start full_pipeline",
            "output": """✅ Workflow started successfully
Workflow ID: cicd-20250815-demo
Status: running
Pattern: sequential
Agents: 6"""
        },
        {
            "command": "agentmesh workflow status cicd-20250815-demo",
            "output": """{
  "id": "cicd-20250815-demo",
  "name": "Full CI/CD Pipeline", 
  "status": "running",
  "pattern": "sequential",
  "created_at": "2025-08-15T08:30:00Z",
  "progress": {
    "completed_agents": 4,
    "total_agents": 6,
    "current_agent": "performance_tester"
  }
}"""
        },
        {
            "command": "agentmesh workflow list",
            "output": """ID                      Name                   Pattern      Status    Created
----------------------- ---------------------- ------------ --------- -------------------
cicd-20250815-demo      Full CI/CD Pipeline    sequential   running   2025-08-15 08:30:00
design-review-456       UI/UX Design Review    graph        completed 2025-08-15 07:15:30

Total: 2 workflows"""
        }
    ]
    
    for sim in simulations:
        print(f"$ {sim['command']}")
        await asyncio.sleep(0.5)
        print(sim['output'])
        print()
        await asyncio.sleep(1)


def create_cli_usage_guide():
    """Create a comprehensive CLI usage guide."""
    return """
# AgentMesh CLI Usage Guide

## Installation
```bash
# Install from project directory
pip install -e .

# Or install from PyPI (when available)
pip install agentmesh-extended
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
curl -X POST "http://localhost:8000/workflows/start" \\
  -H "Content-Type: application/json" \\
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
"""


async def main():
    """Main execution function."""
    print("🛠️  AgentMesh CLI Integration Demo")
    print("=" * 60)
    print("This demonstrates CLI usage for AgentMesh workflows")
    print()
    
    # Check if we're in the right directory
    if not os.path.exists("agentmesh"):
        print("⚠️  Run this from the AgentMesh project root directory")
        print("Current directory:", os.getcwd())
        return 1
    
    # Try real CLI demo
    await demo_real_cli()
    
    # Create usage guide
    print("\n📖 CLI Usage Guide")
    print("=" * 50)
    usage_guide = create_cli_usage_guide()
    
    # Save guide to file
    with open("CLI_USAGE_GUIDE.md", "w") as f:
        f.write(usage_guide)
    
    print("✅ Created CLI_USAGE_GUIDE.md with comprehensive examples")
    
    print("\n🚀 Next Steps:")
    print("1. Install CLI: pip install -e .")
    print("2. Configure: cp .env.example .env")
    print("3. Try commands: agentmesh template list")
    print("4. Read guide: cat CLI_USAGE_GUIDE.md")
    
    return 0


if __name__ == "__main__":
    exit_code = asyncio.run(main())
