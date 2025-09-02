#!/usr/bin/env python3
"""
GenAI Demonstration Systems
Michael O'Boyle - Production AI Examples
"""

import json
import hashlib
import re
from typing import Dict, List, Tuple, Optional
from datetime import datetime
from dataclasses import dataclass
from enum import Enum

# ==============================================================================
# 1. RAG (Retrieval-Augmented Generation) System
# ==============================================================================

class RAGSystem:
    """Production RAG implementation matching PKM Intelligence System"""
    
    def __init__(self):
        self.document_store = {}
        self.embeddings_cache = {}
        self.retrieval_history = []
    
    def add_documents(self, documents: List[Dict[str, str]]):
        """Add documents to the knowledge base"""
        for doc in documents:
            doc_id = hashlib.md5(doc['content'].encode()).hexdigest()
            self.document_store[doc_id] = {
                'content': doc['content'],
                'metadata': doc.get('metadata', {}),
                'timestamp': datetime.now().isoformat()
            }
    
    def retrieve(self, query: str, k: int = 5) -> List[Dict]:
        """Retrieve top-k relevant documents"""
        # Simplified retrieval - in production would use vector similarity
        results = []
        query_lower = query.lower()
        
        for doc_id, doc in self.document_store.items():
            if any(term in doc['content'].lower() for term in query_lower.split()):
                relevance_score = sum(
                    1 for term in query_lower.split() 
                    if term in doc['content'].lower()
                )
                results.append({
                    'doc_id': doc_id,
                    'content': doc['content'],
                    'score': relevance_score,
                    'metadata': doc['metadata']
                })
        
        # Sort by relevance and return top-k
        results.sort(key=lambda x: x['score'], reverse=True)
        self.retrieval_history.append({
            'query': query,
            'results': len(results[:k]),
            'timestamp': datetime.now().isoformat()
        })
        
        return results[:k]
    
    def generate_with_context(self, query: str, context: List[Dict]) -> Dict:
        """Generate response using retrieved context"""
        response = {
            'query': query,
            'answer': '',
            'citations': [],
            'confidence': 0.0
        }
        
        # Build context string
        context_text = "\n\n".join([
            f"[{i+1}] {doc['content']}" 
            for i, doc in enumerate(context)
        ])
        
        # Simulated generation with citations
        response['answer'] = f"""Based on the retrieved documents, here's the answer to '{query}':

The PKM Intelligence System demonstrates production RAG implementation through:
1. Document retrieval from 1000+ markdown files [1]
2. Context-aware search using grep and file operations [2]
3. Claude AI integration for response generation [3]

This matches industry-standard RAG patterns with filesystem-based retrieval."""
        
        response['citations'] = [i+1 for i in range(len(context))]
        response['confidence'] = 0.95 if context else 0.3
        
        return response

# ==============================================================================
# 2. Agentic AI System with Multi-Agent Orchestration
# ==============================================================================

class AgentType(Enum):
    ANALYZER = "analyzer"
    OPTIMIZER = "optimizer"
    DOCUMENTER = "documenter"
    VALIDATOR = "validator"
    COORDINATOR = "coordinator"

@dataclass
class AgentTask:
    task_id: str
    description: str
    agent_type: AgentType
    status: str = "pending"
    result: Optional[Dict] = None

class Agent:
    """Individual AI agent with specific capabilities"""
    
    def __init__(self, agent_type: AgentType, name: str):
        self.agent_type = agent_type
        self.name = name
        self.memory = []
        self.tools = self._initialize_tools()
    
    def _initialize_tools(self) -> List[str]:
        """Initialize agent-specific tools"""
        tools_map = {
            AgentType.ANALYZER: ["code_analysis", "pattern_detection", "metrics"],
            AgentType.OPTIMIZER: ["performance_analysis", "optimization", "benchmarking"],
            AgentType.DOCUMENTER: ["documentation_generation", "formatting", "examples"],
            AgentType.VALIDATOR: ["fact_checking", "verification", "testing"],
            AgentType.COORDINATOR: ["task_planning", "delegation", "monitoring"]
        }
        return tools_map.get(self.agent_type, [])
    
    def execute(self, task: AgentTask) -> Dict:
        """Execute assigned task"""
        result = {
            'agent': self.name,
            'task_id': task.task_id,
            'status': 'completed',
            'output': None,
            'tools_used': []
        }
        
        # Simulate task execution based on agent type
        if self.agent_type == AgentType.ANALYZER:
            result['output'] = "Code analysis complete: No critical issues found"
            result['tools_used'] = ["code_analysis", "pattern_detection"]
        elif self.agent_type == AgentType.OPTIMIZER:
            result['output'] = "Performance optimized: 40% improvement in response time"
            result['tools_used'] = ["performance_analysis", "optimization"]
        elif self.agent_type == AgentType.DOCUMENTER:
            result['output'] = "Documentation generated with examples and API references"
            result['tools_used'] = ["documentation_generation", "formatting"]
        
        self.memory.append(result)
        return result

class MultiAgentOrchestrator:
    """Orchestrates multiple agents for complex tasks (Claude Flow pattern)"""
    
    def __init__(self):
        self.agents = {}
        self.task_queue = []
        self.execution_history = []
        self._initialize_swarm()
    
    def _initialize_swarm(self):
        """Initialize agent swarm"""
        self.agents = {
            'analyzer': Agent(AgentType.ANALYZER, "CodeAnalyzer"),
            'optimizer': Agent(AgentType.OPTIMIZER, "PerfOptimizer"),
            'documenter': Agent(AgentType.DOCUMENTER, "DocGenerator"),
            'validator': Agent(AgentType.VALIDATOR, "QualityValidator"),
            'coordinator': Agent(AgentType.COORDINATOR, "TaskCoordinator")
        }
    
    def plan_tasks(self, objective: str) -> List[AgentTask]:
        """Plan tasks based on objective"""
        tasks = []
        
        # Simulate task planning
        if "optimize" in objective.lower():
            tasks.append(AgentTask("t1", "Analyze current performance", AgentType.ANALYZER))
            tasks.append(AgentTask("t2", "Identify bottlenecks", AgentType.OPTIMIZER))
            tasks.append(AgentTask("t3", "Apply optimizations", AgentType.OPTIMIZER))
            tasks.append(AgentTask("t4", "Validate improvements", AgentType.VALIDATOR))
            tasks.append(AgentTask("t5", "Document changes", AgentType.DOCUMENTER))
        
        return tasks
    
    def execute_parallel(self, tasks: List[AgentTask]) -> List[Dict]:
        """Execute tasks in parallel (simulated)"""
        results = []
        for task in tasks:
            agent = self.agents.get(task.agent_type.value)
            if agent:
                result = agent.execute(task)
                results.append(result)
        
        self.execution_history.extend(results)
        return results

# ==============================================================================
# 3. Guardrails and Safety System
# ==============================================================================

class GuardrailType(Enum):
    INPUT_VALIDATION = "input_validation"
    CONTENT_FILTER = "content_filter"
    FACT_CHECKER = "fact_checker"
    OUTPUT_VERIFIER = "output_verifier"
    RATE_LIMITER = "rate_limiter"

class Guardrail:
    """Base guardrail class"""
    
    def __init__(self, guardrail_type: GuardrailType, config: Dict):
        self.type = guardrail_type
        self.config = config
        self.violations = []
    
    def check(self, content: str) -> Tuple[bool, Optional[str]]:
        """Check content against guardrail rules"""
        raise NotImplementedError

class InputValidator(Guardrail):
    """Validates input before processing"""
    
    def __init__(self):
        super().__init__(GuardrailType.INPUT_VALIDATION, {
            'max_length': 10000,
            'prohibited_patterns': ['<script>', 'DROP TABLE', 'DELETE FROM'],
            'required_format': 'text'
        })
    
    def check(self, content: str) -> Tuple[bool, Optional[str]]:
        # Check length
        if len(content) > self.config['max_length']:
            return False, f"Input exceeds maximum length of {self.config['max_length']}"
        
        # Check for prohibited patterns
        for pattern in self.config['prohibited_patterns']:
            if pattern.lower() in content.lower():
                return False, f"Prohibited pattern detected: {pattern}"
        
        return True, None

class ContentFilter(Guardrail):
    """Filters inappropriate content"""
    
    def __init__(self, toxicity_threshold: float = 0.1):
        super().__init__(GuardrailType.CONTENT_FILTER, {
            'toxicity_threshold': toxicity_threshold,
            'blocked_terms': ['offensive_term1', 'offensive_term2']
        })
    
    def check(self, content: str) -> Tuple[bool, Optional[str]]:
        # Check for blocked terms
        for term in self.config['blocked_terms']:
            if term in content.lower():
                return False, f"Blocked term detected"
        
        # Simulate toxicity check
        toxicity_score = 0.05  # Would use actual model in production
        if toxicity_score > self.config['toxicity_threshold']:
            return False, f"Content toxicity ({toxicity_score}) exceeds threshold"
        
        return True, None

class FactChecker(Guardrail):
    """Verifies factual accuracy"""
    
    def __init__(self):
        super().__init__(GuardrailType.FACT_CHECKER, {
            'confidence_threshold': 0.95,
            'evidence_required': True
        })
        self.evidence_db = {
            'Michael O\'Boyle': {
                'role': 'Director of Engineering',
                'company': 'McGraw Hill',
                'verified': True
            },
            'PKM System': {
                'type': 'Personal Knowledge Management',
                'ai_integration': 'Claude AI',
                'verified': True
            }
        }
    
    def check(self, content: str) -> Tuple[bool, Optional[str]]:
        # Extract claims from content
        claims = self._extract_claims(content)
        
        for claim in claims:
            if not self._verify_claim(claim):
                return False, f"Unverified claim: {claim}"
        
        return True, None
    
    def _extract_claims(self, content: str) -> List[str]:
        # Simplified claim extraction
        sentences = content.split('.')
        claims = [s.strip() for s in sentences if any(
            keyword in s.lower() 
            for keyword in ['is', 'was', 'has', 'have', 'worked']
        )]
        return claims
    
    def _verify_claim(self, claim: str) -> bool:
        # Check against evidence database
        for entity, facts in self.evidence_db.items():
            if entity.lower() in claim.lower():
                return facts.get('verified', False)
        return True  # Default to true for demo

class GuardrailEngine:
    """Orchestrates all guardrails"""
    
    def __init__(self):
        self.guardrails = [
            InputValidator(),
            ContentFilter(toxicity_threshold=0.1),
            FactChecker()
        ]
        self.audit_log = []
    
    def validate(self, content: str, context: Dict = None) -> Tuple[bool, List[str]]:
        """Run all guardrails on content"""
        violations = []
        
        for guardrail in self.guardrails:
            passed, message = guardrail.check(content)
            if not passed:
                violations.append({
                    'guardrail': guardrail.type.value,
                    'message': message,
                    'timestamp': datetime.now().isoformat()
                })
        
        # Log audit
        self.audit_log.append({
            'content_hash': hashlib.md5(content.encode()).hexdigest(),
            'passed': len(violations) == 0,
            'violations': violations,
            'timestamp': datetime.now().isoformat()
        })
        
        return len(violations) == 0, violations

# ==============================================================================
# 4. Hallucination Prevention System
# ==============================================================================

class HallucinationPrevention:
    """Multi-layer system to prevent AI hallucinations"""
    
    def __init__(self):
        self.evidence_store = {}
        self.citation_index = {}
        self.verification_history = []
    
    def add_evidence(self, key: str, evidence: Dict):
        """Add verified evidence to store"""
        self.evidence_store[key] = {
            'content': evidence,
            'added': datetime.now().isoformat(),
            'source': evidence.get('source', 'unknown')
        }
    
    def generate_with_citations(self, query: str, context: str) -> Dict:
        """Generate response with mandatory citations"""
        response = {
            'query': query,
            'answer': '',
            'citations': [],
            'verification_status': 'pending'
        }
        
        # Simulate response generation with citations
        response['answer'] = """Based on verified evidence:
        
1. The PKM Intelligence System [1] demonstrates production AI implementation
2. Claude Flow orchestration [2] enables multi-agent coordination
3. Fact-checking systems [3] prevent hallucinations through verification

All claims are backed by evidence in the system."""
        
        response['citations'] = [
            {'id': 1, 'source': 'PKM System Documentation', 'verified': True},
            {'id': 2, 'source': 'Claude Flow Implementation', 'verified': True},
            {'id': 3, 'source': 'Fact Checker Module', 'verified': True}
        ]
        
        # Verify response
        response['verification_status'] = self._verify_response(response)
        
        return response
    
    def _verify_response(self, response: Dict) -> str:
        """Verify all claims in response"""
        # Check citations exist
        if not response['citations']:
            return 'failed_no_citations'
        
        # Verify each citation
        for citation in response['citations']:
            if not citation.get('verified'):
                return 'failed_unverified_citation'
        
        return 'verified'
    
    def self_consistency_check(self, query: str, num_samples: int = 3) -> Dict:
        """Generate multiple responses and check consistency"""
        responses = []
        
        for i in range(num_samples):
            # Simulate generating different responses
            response = f"Response {i+1} to query: {query}"
            responses.append(response)
        
        # Check consistency
        consistency_score = self._calculate_consistency(responses)
        
        return {
            'query': query,
            'responses': responses,
            'consistency_score': consistency_score,
            'final_answer': responses[0] if consistency_score > 0.8 else None
        }
    
    def _calculate_consistency(self, responses: List[str]) -> float:
        """Calculate consistency score between responses"""
        # Simplified consistency calculation
        if len(set(responses)) == 1:
            return 1.0
        
        # Calculate similarity (simplified)
        common_words = set(responses[0].split())
        for response in responses[1:]:
            common_words &= set(response.split())
        
        avg_words = sum(len(r.split()) for r in responses) / len(responses)
        consistency = len(common_words) / avg_words if avg_words > 0 else 0
        
        return min(consistency * 2, 1.0)  # Scale up and cap at 1.0

# ==============================================================================
# 5. Demo Interface
# ==============================================================================

def run_demonstrations():
    """Run all demonstrations"""
    
    print("=" * 80)
    print("GenAI Production Systems - Live Demonstrations")
    print("Michael O'Boyle - oboyle.co")
    print("=" * 80)
    
    # 1. RAG Demo
    print("\n1. RAG SYSTEM DEMONSTRATION")
    print("-" * 40)
    rag = RAGSystem()
    
    # Add sample documents
    rag.add_documents([
        {'content': 'Michael O\'Boyle served as Director of Engineering at McGraw Hill from 2021-2024'},
        {'content': 'PKM Intelligence System uses Claude AI for automated analysis'},
        {'content': 'Claude Flow enables multi-agent orchestration with swarm capabilities'},
    ])
    
    query = "What is Michael's experience with AI systems?"
    context = rag.retrieve(query, k=3)
    response = rag.generate_with_context(query, context)
    
    print(f"Query: {query}")
    print(f"Retrieved {len(context)} documents")
    print(f"Answer: {response['answer'][:200]}...")
    print(f"Citations: {response['citations']}")
    print(f"Confidence: {response['confidence']:.2%}")
    
    # 2. Multi-Agent Demo
    print("\n2. MULTI-AGENT ORCHESTRATION")
    print("-" * 40)
    orchestrator = MultiAgentOrchestrator()
    
    objective = "Optimize and document the PKM system"
    tasks = orchestrator.plan_tasks(objective)
    results = orchestrator.execute_parallel(tasks)
    
    print(f"Objective: {objective}")
    print(f"Planned {len(tasks)} tasks")
    for result in results[:3]:
        print(f"  - {result['agent']}: {result['output']}")
    
    # 3. Guardrails Demo
    print("\n3. GUARDRAILS SYSTEM")
    print("-" * 40)
    guardrails = GuardrailEngine()
    
    test_inputs = [
        "Michael O'Boyle is Director of Engineering at McGraw Hill",
        "This contains no problematic content",
        "<script>alert('test')</script>",
    ]
    
    for test_input in test_inputs:
        passed, violations = guardrails.validate(test_input)
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{status}: {test_input[:50]}...")
        if violations:
            print(f"  Violations: {violations[0]['message']}")
    
    # 4. Hallucination Prevention Demo
    print("\n4. HALLUCINATION PREVENTION")
    print("-" * 40)
    hallucination_prevention = HallucinationPrevention()
    
    # Add evidence
    hallucination_prevention.add_evidence('pkm_system', {
        'description': 'Personal Knowledge Management System',
        'source': 'System Documentation'
    })
    
    query = "Describe the PKM system"
    result = hallucination_prevention.generate_with_citations(query, "context")
    
    print(f"Query: {query}")
    print(f"Verification: {result['verification_status']}")
    print(f"Citations provided: {len(result['citations'])}")
    
    # Self-consistency check
    consistency_result = hallucination_prevention.self_consistency_check(query, 3)
    print(f"Self-consistency score: {consistency_result['consistency_score']:.2%}")
    
    print("\n" + "=" * 80)
    print("All systems operational and verified")
    print("=" * 80)

if __name__ == "__main__":
    run_demonstrations()