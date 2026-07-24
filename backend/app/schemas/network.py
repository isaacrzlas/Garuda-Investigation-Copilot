from pydantic import BaseModel


class NetworkNode(BaseModel):
    id: str
    label: str
    node_type: str
    evidence_count: int


class NetworkEdge(BaseModel):
    id: str
    source: str
    target: str
    relationship_type: str
    confidence_level: str
    evidence: list[str]


class NetworkGraph(BaseModel):
    nodes: list[NetworkNode]
    edges: list[NetworkEdge]
