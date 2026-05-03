import networkx as nx
from typing import List, Dict

class GraphService:
    def __init__(self):
        # Using NetworkX for in-memory graph MVP. 
        # For production Phase 2, this connects to Neo4j.
        self.graph = nx.MultiDiGraph()

    def add_patient_node(self, patient_id: str):
        self.graph.add_node(patient_id, type="Patient")

    def add_clinical_relation(self, patient_id: str, entity_type: str, entity_value: str, relationship: str):
        """e.g., patient_id, 'Medication', 'Metformin', 'PRESCRIBED'"""
        node_id = f"{entity_type}_{entity_value}"
        self.graph.add_node(node_id, type=entity_type, name=entity_value)
        self.graph.add_edge(patient_id, node_id, relation=relationship)

    def get_patient_subgraph(self, patient_id: str) -> Dict:
        """Extracts the immediate relationships for a patient to feed to the LLM."""
        if patient_id not in self.graph:
            return {}
        
        edges = self.graph.edges(patient_id, data=True)
        relations =[]
        for u, v, data in edges:
            relations.append(f"{u} -> {data['relation']} -> {v}")
        
        return {"patient": patient_id, "relationships": relations}

graph_service = GraphService()