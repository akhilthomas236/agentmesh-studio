"""
Command Line Interface for AgentMesh
"""

import click
import asyncio
import yaml
import json
import os
from datetime import datetime
from typing import Dict, Any

from agentmesh.core.orchestrator import OrchestrationEngine


@click.group()
@click.version_option(version="2.0.0")
def cli():
    """AgentMesh Extended - Multi-Agent Orchestration Platform"""
    pass


@cli.group()
def workflow():
    """Workflow management commands"""
    pass


@cli.group()
def template():
    """Template management commands"""
    pass


@cli.command()
@click.option('--host', default='localhost', help='Server host')
@click.option('--port', default=8000, help='Server port')
@click.option('--dev', is_flag=True, help='Development mode with auto-reload')
def server(host: str, port: int, dev: bool):
    """Start the AgentMesh API server"""
    import uvicorn
    
    uvicorn.run(
        "agentmesh.api.main:app",
        host=host,
        port=port,
        reload=dev
    )


@workflow.command('start')
@click.argument('workflow_name')
@click.option('--config', '-c', help='Path to workflow configuration file')
@click.option('--pattern', '-p', default='sequential', 
              type=click.Choice(['sequential', 'round_robin', 'graph', 'swarm']),
              help='Orchestration pattern to use')
@click.option('--output', '-o', type=click.Choice(['json', 'yaml']), default='json',
              help='Output format')
def start_workflow(workflow_name: str, config: str, pattern: str, output: str):
    """Start a new workflow execution"""
    
    async def _start():
        # Initialize orchestrator
        orchestrator_config = {
            "default_model": os.getenv("DEFAULT_MODEL", "gpt-4"),
            "openai_api_key": os.getenv("OPENAI_API_KEY"),
            "timeout_seconds": int(os.getenv("TIMEOUT_SECONDS", "300"))
        }
        
        orchestrator = OrchestrationEngine(orchestrator_config)
        
        # Load workflow configuration
        if config:
            config_path = config
        else:
            # Try to find template
            for category in ["cicd", "design", "development", "onboarding"]:
                potential_path = f"workflows/{category}/{workflow_name}.yaml"
                if os.path.exists(potential_path):
                    config_path = potential_path
                    break
            else:
                click.echo(f"Error: Workflow template '{workflow_name}' not found")
                return
        
        if not os.path.exists(config_path):
            click.echo(f"Error: Configuration file '{config_path}' not found")
            return
        
        try:
            with open(config_path, 'r') as f:
                workflow_config = yaml.safe_load(f)
            
            workflow_id = await orchestrator.start_workflow(workflow_config, pattern)
            
            result = {
                "workflow_id": workflow_id,
                "status": "started",
                "timestamp": datetime.utcnow().isoformat()
            }
            
            if output == 'json':
                click.echo(json.dumps(result, indent=2))
            else:
                click.echo(yaml.dump(result, default_flow_style=False))
                
        except Exception as e:
            click.echo(f"Error starting workflow: {e}")
    
    asyncio.run(_start())


@workflow.command('status')
@click.argument('workflow_id')
@click.option('--output', '-o', type=click.Choice(['json', 'yaml']), default='json',
              help='Output format')
def workflow_status(workflow_id: str, output: str):
    """Get the status of a workflow"""
    
    async def _status():
        orchestrator_config = {
            "default_model": os.getenv("DEFAULT_MODEL", "gpt-4"),
            "openai_api_key": os.getenv("OPENAI_API_KEY"),
            "timeout_seconds": int(os.getenv("TIMEOUT_SECONDS", "300"))
        }
        
        orchestrator = OrchestrationEngine(orchestrator_config)
        workflow = await orchestrator.get_workflow_status(workflow_id)
        
        if not workflow:
            click.echo(f"Error: Workflow '{workflow_id}' not found")
            return
        
        result = workflow.to_dict()
        
        if output == 'json':
            click.echo(json.dumps(result, indent=2))
        else:
            click.echo(yaml.dump(result, default_flow_style=False))
    
    asyncio.run(_status())


@workflow.command('list')
@click.option('--output', '-o', type=click.Choice(['json', 'yaml', 'table']), default='table',
              help='Output format')
def list_workflows(output: str):
    """List all workflows"""
    
    async def _list():
        orchestrator_config = {
            "default_model": os.getenv("DEFAULT_MODEL", "gpt-4"),
            "openai_api_key": os.getenv("OPENAI_API_KEY"),
            "timeout_seconds": int(os.getenv("TIMEOUT_SECONDS", "300"))
        }
        
        orchestrator = OrchestrationEngine(orchestrator_config)
        workflows = await orchestrator.list_workflows()
        
        if output == 'table':
            click.echo(f"{'ID':<36} {'Name':<25} {'Pattern':<12} {'Status':<10} {'Created':<20}")
            click.echo("-" * 105)
            for workflow in workflows:
                name = workflow.config.get('name', 'Unknown')[:24]
                created = workflow.created_at.strftime('%Y-%m-%d %H:%M:%S')
                click.echo(f"{workflow.id:<36} {name:<25} {workflow.pattern:<12} {workflow.status.value:<10} {created:<20}")
        else:
            result = [workflow.to_dict() for workflow in workflows]
            if output == 'json':
                click.echo(json.dumps(result, indent=2))
            else:
                click.echo(yaml.dump(result, default_flow_style=False))
    
    asyncio.run(_list())


@workflow.command('stop')
@click.argument('workflow_id')
def stop_workflow(workflow_id: str):
    """Stop a running workflow"""
    
    async def _stop():
        orchestrator_config = {
            "default_model": os.getenv("DEFAULT_MODEL", "gpt-4"),
            "openai_api_key": os.getenv("OPENAI_API_KEY"),
            "timeout_seconds": int(os.getenv("TIMEOUT_SECONDS", "300"))
        }
        
        orchestrator = OrchestrationEngine(orchestrator_config)
        success = await orchestrator.stop_workflow(workflow_id)
        
        if success:
            click.echo(f"Workflow '{workflow_id}' stopped successfully")
        else:
            click.echo(f"Error: Could not stop workflow '{workflow_id}' (not found or not running)")
    
    asyncio.run(_stop())


@workflow.command('logs')
@click.argument('workflow_id')
@click.option('--agent', help='Filter logs by agent name')
@click.option('--follow', '-f', is_flag=True, help='Follow log output')
def workflow_logs(workflow_id: str, agent: str, follow: bool):
    """View workflow execution logs"""
    # In a real implementation, this would stream logs
    click.echo(f"Viewing logs for workflow: {workflow_id}")
    if agent:
        click.echo(f"Filtering by agent: {agent}")
    if follow:
        click.echo("Following logs (Ctrl+C to exit)...")
    
    # Placeholder log entries
    logs = [
        f"[{datetime.utcnow().isoformat()}] INFO: Workflow {workflow_id} started",
        f"[{datetime.utcnow().isoformat()}] INFO: Agent execution completed"
    ]
    
    for log in logs:
        click.echo(log)


@template.command('list')
@click.option('--category', help='Filter by category')
@click.option('--output', '-o', type=click.Choice(['json', 'yaml', 'table']), default='table',
              help='Output format')
def list_templates(category: str, output: str):
    """List available workflow templates"""
    templates = []
    workflows_dir = "workflows"
    
    if os.path.exists(workflows_dir):
        for cat in os.listdir(workflows_dir):
            if category and cat != category:
                continue
                
            cat_path = os.path.join(workflows_dir, cat)
            if os.path.isdir(cat_path):
                for template_file in os.listdir(cat_path):
                    if template_file.endswith(".yaml"):
                        template_path = os.path.join(cat_path, template_file)
                        try:
                            with open(template_path, 'r') as f:
                                template_config = yaml.safe_load(f)
                                templates.append({
                                    "name": template_config.get("name", template_file),
                                    "description": template_config.get("description", ""),
                                    "category": cat,
                                    "filename": template_file.replace('.yaml', ''),
                                    "pattern": template_config.get("pattern", "sequential")
                                })
                        except Exception as e:
                            click.echo(f"Warning: Could not load template {template_path}: {e}")
    
    if output == 'table':
        click.echo(f"{'Name':<30} {'Category':<12} {'Pattern':<12} {'Description':<50}")
        click.echo("-" * 106)
        for template in templates:
            name = template['name'][:29]
            desc = template['description'][:49]
            click.echo(f"{name:<30} {template['category']:<12} {template['pattern']:<12} {desc:<50}")
    else:
        if output == 'json':
            click.echo(json.dumps(templates, indent=2))
        else:
            click.echo(yaml.dump(templates, default_flow_style=False))


@template.command('show')
@click.argument('template_name')
@click.option('--category', help='Template category')
def show_template(template_name: str, category: str):
    """Show template configuration"""
    
    # Find template file
    template_path = None
    
    if category:
        potential_path = f"workflows/{category}/{template_name}.yaml"
        if os.path.exists(potential_path):
            template_path = potential_path
    else:
        for cat in ["cicd", "design", "development", "onboarding"]:
            potential_path = f"workflows/{cat}/{template_name}.yaml"
            if os.path.exists(potential_path):
                template_path = potential_path
                break
    
    if not template_path:
        click.echo(f"Error: Template '{template_name}' not found")
        return
    
    try:
        with open(template_path, 'r') as f:
            content = f.read()
        click.echo(content)
    except Exception as e:
        click.echo(f"Error reading template: {e}")


if __name__ == '__main__':
    cli()
