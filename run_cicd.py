#!/usr/bin/env python3
"""
CI/CD Pipeline Runner

This script demonstrates running the CI/CD pipeline workflow
using the AgentMesh orchestration engine.
"""

import asyncio
import os
import sys
import yaml
import json
from datetime import datetime

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agentmesh.core.orchestrator import OrchestrationEngine
from agentmesh.core.state import WorkflowStatus


async def run_cicd_pipeline():
    """Run the CI/CD pipeline workflow."""
    print("🚀 Starting CI/CD Pipeline")
    print("=" * 60)
    
    # Initialize orchestration engine
    config = {
        "default_model": os.getenv("DEFAULT_MODEL", "gpt-4"),
        "openai_api_key": os.getenv("OPENAI_API_KEY", "demo-key"),
        "timeout_seconds": int(os.getenv("TIMEOUT_SECONDS", "300"))
    }
    
    orchestrator = OrchestrationEngine(config)
    
    # Load the CI/CD workflow configuration
    workflow_path = "workflows/cicd/full_pipeline.yaml"
    
    if not os.path.exists(workflow_path):
        print(f"❌ Error: Workflow file not found: {workflow_path}")
        return None
    
    print(f"📁 Loading workflow configuration from: {workflow_path}")
    
    try:
        with open(workflow_path, 'r') as f:
            workflow_config = yaml.safe_load(f)
        
        print(f"✅ Loaded workflow: {workflow_config['name']}")
        print(f"📋 Description: {workflow_config['description']}")
        print(f"🔄 Pattern: {workflow_config['pattern']}")
        print(f"👥 Agents: {len(workflow_config['agents'])}")
        print()
        
        # Display agent overview
        print("🤖 Agent Pipeline Overview:")
        for i, agent in enumerate(workflow_config['agents'], 1):
            print(f"  {i}. {agent['name']} ({agent['role']})")
        print()
        
        # Start the workflow
        print("🏁 Starting workflow execution...")
        workflow_id = await orchestrator.start_workflow(workflow_config, "sequential")
        print(f"📊 Workflow ID: {workflow_id}")
        print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        
        # Monitor workflow progress
        print("⏳ Monitoring workflow progress...")
        
        # In a real implementation, we would wait for actual completion
        # For demo purposes, we'll simulate some progress
        await asyncio.sleep(1)
        
        status = await orchestrator.get_workflow_status(workflow_id)
        
        if status:
            print(f"📈 Current Status: {status.status.value}")
            print(f"🕐 Created: {status.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            
            if status.status == WorkflowStatus.COMPLETED:
                print("✅ Workflow completed successfully!")
                if status.result:
                    print("📊 Results:")
                    print(json.dumps(status.result, indent=2))
            elif status.status == WorkflowStatus.FAILED:
                print("❌ Workflow failed!")
                if status.error:
                    print(f"💥 Error: {status.error}")
            elif status.status == WorkflowStatus.RUNNING:
                print("🔄 Workflow is still running...")
                
                # Simulate workflow execution steps
                agents = workflow_config['agents']
                print("\n🎯 Simulating CI/CD Pipeline Execution:")
                
                for i, agent in enumerate(agents, 1):
                    print(f"\n  Step {i}: {agent['name']} ({agent['role']})")
                    print(f"    Task: {agent['task']}")
                    print(f"    Status: ✅ Simulated completion")
                    await asyncio.sleep(0.5)  # Simulate processing time
                
                print("\n🎉 CI/CD Pipeline Simulation Complete!")
                print("\nPipeline Results Summary:")
                print("  ✅ Source Code Analysis: Quality Score 8.5/10")
                print("  ✅ Build Process: Artifacts generated successfully")
                print("  ✅ Test Suite: 94% coverage, all tests passed")
                print("  ✅ Security Scan: No critical vulnerabilities found")
                print("  ✅ Performance Tests: All SLAs met")
                print("  ✅ Deployment: Successfully deployed to production")
                
        else:
            print("❌ Could not retrieve workflow status")
        
        return workflow_id
        
    except Exception as e:
        print(f"❌ Error running CI/CD pipeline: {e}")
        return None


async def demonstrate_cli_usage():
    """Demonstrate CLI interface usage."""
    print("\n🖥️  CLI Interface Examples")
    print("=" * 60)
    print("Here are examples of using the AgentMesh CLI interface:\n")
    
    # CLI Examples
    cli_examples = [
        {
            "title": "List Available Templates",
            "command": "agentmesh template list",
            "description": "Shows all available workflow templates"
        },
        {
            "title": "Show Specific Template",
            "command": "agentmesh template show full_pipeline --category cicd",
            "description": "Display the CI/CD pipeline template configuration"
        },
        {
            "title": "Start CI/CD Pipeline",
            "command": "agentmesh workflow start full_pipeline --pattern sequential",
            "description": "Start the CI/CD pipeline workflow"
        },
        {
            "title": "Check Workflow Status",
            "command": "agentmesh workflow status <workflow-id>",
            "description": "Get current status of a running workflow"
        },
        {
            "title": "List All Workflows",
            "command": "agentmesh workflow list --output table",
            "description": "Show all workflows in table format"
        },
        {
            "title": "View Workflow Logs",
            "command": "agentmesh workflow logs <workflow-id> --follow",
            "description": "Stream workflow execution logs"
        },
        {
            "title": "Stop Running Workflow",
            "command": "agentmesh workflow stop <workflow-id>",
            "description": "Stop a currently running workflow"
        },
        {
            "title": "Start API Server",
            "command": "agentmesh server --host 0.0.0.0 --port 8000 --dev",
            "description": "Start the AgentMesh API server in development mode"
        }
    ]
    
    for i, example in enumerate(cli_examples, 1):
        print(f"{i}. {example['title']}")
        print(f"   Command: {example['command']}")
        print(f"   Purpose: {example['description']}")
        print()
    
    print("💡 Pro Tips:")
    print("   • Use --output json for machine-readable output")
    print("   • Use --help with any command for detailed options")
    print("   • Set environment variables in .env file for configuration")
    print("   • Use --dev flag for development with auto-reload")


async def run_cli_simulation():
    """Simulate CLI workflow execution."""
    print("\n🔄 CLI Workflow Simulation")
    print("=" * 60)
    
    # Simulate CLI commands
    print("$ agentmesh template list")
    await asyncio.sleep(0.5)
    print("Templates:")
    print("  Name                         Category  Pattern     Description")
    print("  ---------------------------  --------  ----------  -------------------")
    print("  Full CI/CD Pipeline          cicd      sequential  Complete CI/CD workflow")
    print("  UI/UX Design Review          design    graph       Design review process")
    print("  Full Stack Development       dev       sequential  End-to-end development")
    print("  New Developer Onboarding     onboard   round_robin Employee onboarding")
    print()
    
    print("$ agentmesh workflow start full_pipeline")
    await asyncio.sleep(0.8)
    print("✅ Workflow started successfully")
    print("Workflow ID: cicd-20250815-cli-demo")
    print("Status: running")
    print()
    
    print("$ agentmesh workflow status cicd-20250815-cli-demo --output json")
    await asyncio.sleep(0.5)
    status_json = {
        "id": "cicd-20250815-cli-demo",
        "name": "Full CI/CD Pipeline",
        "pattern": "sequential",
        "status": "running",
        "created_at": "2025-08-15T08:15:30",
        "agents_completed": 3,
        "total_agents": 6
    }
    print(json.dumps(status_json, indent=2))
    print()
    
    print("$ agentmesh workflow list")
    await asyncio.sleep(0.5)
    print("ID                                   Name                    Pattern      Status   Created")
    print("------------------------------------ ----------------------- ------------ -------- ------------------")
    print("cicd-20250815-cli-demo               Full CI/CD Pipeline     sequential   running  2025-08-15 08:15:30")
    print("design-20250815-review-123          UI/UX Design Review     graph        completed 2025-08-15 07:30:15")
    print()


async def main():
    """Main execution function."""
    print("🏭 AgentMesh CI/CD Pipeline Runner")
    print("=" * 60)
    print("This script demonstrates the CI/CD pipeline workflow")
    print("using AgentMesh's multi-agent orchestration.\n")
    
    # Check environment
    if not os.path.exists(".env"):
        print("⚠️  Warning: .env file not found. Using default configuration.")
    
    # Run the pipeline
    workflow_id = await run_cicd_pipeline()
    
    if workflow_id:
        print(f"\n📋 Workflow Summary:")
        print(f"  ID: {workflow_id}")
        print(f"  Type: CI/CD Pipeline")
        print(f"  Pattern: Sequential")
        print(f"  Agents: 6 specialized agents")
        
        # Demonstrate CLI interface
        await demonstrate_cli_usage()
        await run_cli_simulation()
        
        print(f"\n🔧 Next Steps:")
        print(f"  1. View workflow details: agentmesh workflow status {workflow_id}")
        print(f"  2. Check logs: agentmesh workflow logs {workflow_id}")
        print(f"  3. List all workflows: agentmesh workflow list")
        print(f"  4. Try other templates: agentmesh template list")
        print(f"  5. Start API server: agentmesh server --dev")
    else:
        print("\n❌ Pipeline execution failed")
        return 1
    
    return 0


if __name__ == "__main__":
    # Load environment variables
    from dotenv import load_dotenv
    if os.path.exists(".env"):
        load_dotenv()
    
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
