export interface NetworkNode {
  id: string;
  label: string;
  node_type: string;
  evidence_count: number;
}

export interface NetworkEdge {
  id: string;
  source: string;
  target: string;
  relationship_type: string;
  confidence_level: string;
  evidence: string[];
}

export interface NetworkGraph {
  nodes: NetworkNode[];
  edges: NetworkEdge[];
}
