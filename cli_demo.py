#!/usr/bin/env python3
"""
AgentMesh CLI Interface Demo

This script demonstrates how to use the AgentMesh CLI interface
for workflow management and orchestration.
"""

import subprocess
import asyncio
import os
import sys
import json
from datetime import datetime

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def run_cli_command(command, simulate=True):
    """Run a CLI command (simulated or real)."""
    print(f"$ {command}")
    
    if simulate:
        # Simulate command execution for demo purposes
        return simulate_command_output(command)
    else:
        try:
            result = subprocess.run(command.split(), capture_output=True, text=True)
            return result.stdout, result.stderr
        except Exception as e:
            return "", str(e)


def simulate_command_output(command):
    """Simulate CLI command outputs for demo purposes."""
    if "template list" in command:
        return """Templates:
Name                         Category  Pattern     Description
---------------------------  --------  ----------  ---------------------------------------------------
Full CI/CD Pipeline          cicd      sequential  Complete CI/CD workflow with build, test, security scan, and deployment
UI/UX Design Review Process  design    graph       Comprehensive design review workflow with multiple stakeholder feedback
Full Stack Development       development sequential End-to-end development process from requirements to deployment
New Developer Onboarding     onboarding round_robin Complete onboarding process for new software developers

Total: 4 templates""", ""
    
    elif "template show" in command:
        return """# CI/CD Pipeline Workflow
# Complete pipeline from code commit to deployment

name: "Full CI/CD Pipeline"
description: "Complete CI/CD workflow with build, test, security scan, and deployment"
pattern: "sequential"

agents:
  - name: "source_analyzer"
    type: "assistant"
    role: "Code Quality Analyst"
    task: "Analyze the source code changes and provide quality assessment"
...""", ""
    
    elif "workflow start" in command:
        workflow_id = f"workflow-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        return f"""Workflow started successfully!
Workflow ID: {workflow_id}
Status: running
Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}""", ""
    
    elif "workflow status" in command:
        return """{
  "id": "workflow-20250815-081530",
  "name": "Full CI/CD Pipeline",
  "pattern": "sequential",
  "status": "running",
  "created_at": "2025-08-15T08:15:30Z",
  "agents": [
    {
      "name": "source_analyzer",
      "status": "completed",
      "result": "Quality score: 8.5/10"
    },
    {
      "name": "build_manager", 
      "status": "completed",
      "result": "Build successful"
    },
    {
      "name": "test_orchestrator",
      "status": "running",
      "result": null
    }
  ]
}""", ""
    
    elif "workflow list" in command:
        return """ID                                   Name                    Pattern      Status     Created
------------------------------------ ----------------------- ------------ ---------- --------------------
workflow-20250815-081530             Full CI/CD Pipeline     sequential   running    2025-08-15 08:15:30
design-20250815-080245               UI/UX Design Review     graph        completed  2025-08-15 08:02:45
dev-20250815-073012                  Full Stack Development  sequential   completed  2025-08-15 07:30:12

Total: 3 workflows""", ""
    
    elif "workflow logs" in command:
        return """[2025-08-15 08:15:30] INFO: Workflow started: Full CI/CD Pipeline
[2025-08-15 08:15:31] INFO: Agent 'source_analyzer' started
[2025-08-15 08:15:35] INFO: Agent 'source_analyzer' completed - Quality score: 8.5/10
[2025-08-15 08:15:36] INFO: Agent 'build_manager' started
[2025-08-15 08:15:42] INFO: Agent 'build_manager' completed - Build successful
[2025-08-15 08:15:43] INFO: Agent 'test_orchestrator' started
[2025-08-15 08:15:45] INFO: Running unit tests...
[2025-08-15 08:15:47] INFO: Unit tests completed: 156/156 passed""", ""
    
    elif "server" in command:
        return """Starting AgentMesh API server...
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345]
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.""", ""
    
    else:
        return "Command not recognized", ""


async def demo_basic_cli_usage():
    """Demonstrate basic CLI usage."""
    print("🖥️  Basic CLI Commands Demo")
    print("=" * 50)
    print("Let's explore the basic AgentMesh CLI commands:\n")
    
    # 1. List templates
    print("1️⃣  List Available Templates")
    print("-" * 30)
    stdout, stderr = run_cli_command("agentmesh template list")
    print(stdout)
    await asyncio.sleep(1)
    print()
    
    # 2. Show specific template
    print("2️⃣  Show Template Details")
    print("-" * 30)
    stdout, stderr = run_cli_command("agentmesh template show full_pipeline --category cicd")
    print(stdout)
    await asyncio.sleep(1)
    print()
    
    # 3. Start workflow
    print("3️⃣  Start CI/CD Workflow")
    print("-" * 30)
    stdout, stderr = run_cli_command("agentmesh workflow start full_pipeline --pattern sequential")
    print(stdout)
    await asyncio.sleep(1)
    print()


async def demo_workflow_management():
    """Demonstrate workflow management commands."""
    print("🔄 Workflow Management Demo")
    print("=" * 50)
    print("Managing workflows through the CLI:\n")
    
    # 1. Check workflow status
    print("1️⃣  Check Workflow Status")
    print("-" * 30)
    stdout, stderr = run_cli_command("agentmesh workflow status workflow-20250815-081530 --output json")
    print(stdout)
    await asyncio.sleep(1)
    print()
    
    # 2. List all workflows
    print("2️⃣  List All Workflows")
    print("-" * 30)
    stdout, stderr = run_cli_command("agentmesh workflow list --output table")
    print(stdout)
    await asyncio.sleep(1)
    print()
    
    # 3. View workflow logs
    print("3️⃣  View Workflow Logs")
    print("-" * 30)
    stdout, stderr = run_cli_command("agentmesh workflow logs workflow-20250815-081530")
    print(stdout)
    await asyncio.sleep(1)
    print()


async def demo_advanced_cli_features():
    """Demonstrate advanced CLI features."""
    print("⚡ Advanced CLI Features")
    print("=" * 50)
    print("Advanced command options and features:\n")
    
    advanced_examples = [
        {
            "title": "JSON Output Format",
            "command": "agentmesh workflow list --output json",
            "description": "Get machine-readable JSON output"
        },
        {
            "title": "Filter by Category", 
            "command": "agentmesh template list --category cicd",
            "description": "Filter templates by category"
        },
        {
            "title": "Follow Logs",
            "command": "agentmesh workflow logs <workflow-id> --follow",
            "description": "Stream logs in real-time"
        },
        {
            "title": "Custom Configuration",
            "command": "agentmesh workflow start full_pipeline --config /path/to/custom.yaml",
            "description": "Use custom workflow configuration"
        },
        {
            "title": "Development Server",
            "command": "agentmesh server --dev --port 8000",
            "description": "Start server with auto-reload"
        }
    ]
    
    for i, example in enumerate(advanced_examples, 1):
        print(f"{i}️⃣  {example['title']}")
        print(f"   Command: {example['command']}")
        print(f"   Purpose: {example['description']}")
        print()


async def demo_api_server():
    """Demonstrate starting the API server."""
    print("🚀 API Server Demo")
    print("=" * 50)
    print("Starting the AgentMesh API server:\n")
    
    stdout, stderr = run_cli_command("agentmesh server --host 0.0.0.0 --port 8000 --dev")
    print(stdout)
    print()
    
    print("📡 API Endpoints Available:")
    print("   • GET  /health              - Health check")
    print("   • GET  /templates           - List templates")
    print("   • POST /workflows/start     - Start workflow")
    print("   • GET  /workflows           - List workflows")
    print("   • GET  /workflows/{id}      - Get workflow status")
    print("   • POST /workflows/{id}/stop - Stop workflow")
    print()


def show_cli_help():
    """Show CLI help and usage information."""
    print("📚 CLI Help & Usage")
    print("=" * 50)
    
    help_sections = {
        "Global Options": [
            "--help, -h     Show help message",
            "--version      Show version information"
        ],
        "Template Commands": [
            "list           List available templates",
            "show <name>    Show template configuration"
        ],
        "Workflow Commands": [
            "start <name>   Start a new workflow",
            "status <id>    Get workflow status", 
            "list           List all workflows",
            "logs <id>      View workflow logs",
            "stop <id>      Stop running workflow"
        ],
        "Server Commands": [
            "server         Start API server"
        ],
        "Output Formats": [
            "--output json  JSON output",
            "--output yaml  YAML output", 
            "--output table Table output (default)"
        ]
    }
    
    for section, commands in help_sections.items():
        print(f"\n{section}:")
        for command in commands:
            print(f"   {command}")
    
    print(f"\n💡 Tips:")
    print(f"   • Use 'agentmesh <command> --help' for detailed help")
    print(f"   • Set environment variables in .env file")
    print(f"   • Use --dev flag for development with auto-reload")
    print()


async def main():
    """Main demo execution."""
    print("🎯 AgentMesh CLI Interface Demo")
    print("=" * 60)
    print("This demo shows how to use the AgentMesh CLI for")
    print("workflow orchestration and management.\n")
    
    try:
        # Show help first
        show_cli_help()
        
        # Basic CLI usage
        await demo_basic_cli_usage()
        
        # Workflow management
        await demo_workflow_management()
        
        # Advanced features
        await demo_advanced_cli_features()
        
        # API server demo
        await demo_api_server()
        
        print("✅ CLI Demo Complete!")
        print("=" * 60)
        print("\n🚀 Ready to Use AgentMesh CLI:")
        print("   1. Install dependencies: pip install -r requirements.txt")
        print("   2. Configure environment: cp .env.example .env")
        print("   3. Start using: agentmesh template list")
        print("   4. Get help: agentmesh --help")
        
        return 0
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
