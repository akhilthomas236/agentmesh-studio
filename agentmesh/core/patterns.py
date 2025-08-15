"""
Workflow execution patterns
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List
import asyncio
import logging

logger = logging.getLogger(__name__)


class WorkflowPattern(ABC):
    """Base class for workflow execution patterns."""
    
    @abstractmethod
    async def execute(self, config: Dict[str, Any], executor) -> Dict[str, Any]:
        """Execute the workflow pattern."""
        pass


class SequentialPattern(WorkflowPattern):
    """Sequential execution pattern - agents execute one after another."""
    
    async def execute(self, config: Dict[str, Any], executor) -> Dict[str, Any]:
        """Execute agents sequentially."""
        agents = config.get('agents', [])
        results = []
        context = {}
        
        for agent_config in agents:
            logger.info(f"Executing agent: {agent_config.get('name')}")
            
            # Pass context from previous agents
            agent_config['context'] = context
            
            result = await executor.execute_agent(agent_config)
            results.append(result)
            
            # Update context for next agent
            context.update(result.get('outputs', {}))
            
        return {
            'pattern': 'sequential',
            'results': results,
            'final_context': context
        }


class RoundRobinPattern(WorkflowPattern):
    """Round-robin execution pattern - agents take turns in cycles."""
    
    async def execute(self, config: Dict[str, Any], executor) -> Dict[str, Any]:
        """Execute agents in round-robin fashion."""
        agents = config.get('agents', [])
        max_rounds = config.get('max_rounds', 3)
        results = []
        context = {}
        
        for round_num in range(max_rounds):
            round_results = []
            
            for agent_config in agents:
                logger.info(f"Round {round_num + 1}: Executing agent {agent_config.get('name')}")
                
                agent_config['context'] = context
                agent_config['round'] = round_num + 1
                
                result = await executor.execute_agent(agent_config)
                round_results.append(result)
                
                # Update shared context
                context.update(result.get('outputs', {}))
                
            results.append({
                'round': round_num + 1,
                'results': round_results
            })
            
        return {
            'pattern': 'round_robin',
            'rounds': results,
            'final_context': context
        }


class GraphPattern(WorkflowPattern):
    """Graph-based execution pattern with dependencies."""
    
    async def execute(self, config: Dict[str, Any], executor) -> Dict[str, Any]:
        """Execute agents based on dependency graph."""
        nodes = config.get('nodes', [])
        edges = config.get('edges', [])
        
        # Build dependency graph
        dependencies = {}
        for edge in edges:
            target = edge['to']
            source = edge['from']
            if target not in dependencies:
                dependencies[target] = []
            dependencies[target].append(source)
            
        # Topological sort for execution order
        executed = set()
        results = {}
        context = {}
        
        async def execute_node(node_id: str):
            if node_id in executed:
                return
                
            # Wait for dependencies
            if node_id in dependencies:
                for dep in dependencies[node_id]:
                    await execute_node(dep)
                    
            # Find node config
            node_config = next(n for n in nodes if n['id'] == node_id)
            
            logger.info(f"Executing graph node: {node_config.get('name')}")
            
            node_config['context'] = context
            result = await executor.execute_agent(node_config)
            
            results[node_id] = result
            executed.add(node_id)
            context.update(result.get('outputs', {}))
            
        # Execute all nodes
        tasks = [execute_node(node['id']) for node in nodes]
        await asyncio.gather(*tasks)
        
        return {
            'pattern': 'graph',
            'results': results,
            'final_context': context
        }


class SwarmPattern(WorkflowPattern):
    """Swarm execution pattern - parallel execution with coordination."""
    
    async def execute(self, config: Dict[str, Any], executor) -> Dict[str, Any]:
        """Execute agents in parallel swarm pattern."""
        agents = config.get('agents', [])
        coordination_strategy = config.get('coordination', 'parallel')
        
        if coordination_strategy == 'parallel':
            return await self._parallel_execution(agents, executor)
        elif coordination_strategy == 'consensus':
            return await self._consensus_execution(agents, executor)
        else:
            raise ValueError(f"Unknown coordination strategy: {coordination_strategy}")
            
    async def _parallel_execution(self, agents: List[Dict], executor) -> Dict[str, Any]:
        """Execute all agents in parallel."""
        tasks = []
        
        for agent_config in agents:
            logger.info(f"Starting parallel agent: {agent_config.get('name')}")
            task = executor.execute_agent(agent_config)
            tasks.append(task)
            
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        return {
            'pattern': 'swarm_parallel',
            'results': results
        }
        
    async def _consensus_execution(self, agents: List[Dict], executor) -> Dict[str, Any]:
        """Execute agents and reach consensus."""
        # First, get all agent outputs
        tasks = [executor.execute_agent(agent) for agent in agents]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Then run consensus agent
        consensus_config = {
            'name': 'consensus_agent',
            'role': 'coordinator',
            'task': 'Analyze all agent outputs and provide final consensus',
            'context': {'agent_outputs': results}
        }
        
        consensus_result = await executor.execute_agent(consensus_config)
        
        return {
            'pattern': 'swarm_consensus',
            'agent_results': results,
            'consensus': consensus_result
        }
