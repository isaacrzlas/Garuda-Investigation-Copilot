from collections import defaultdict

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.case import CaseEntity, CrimeCase
from app.schemas.network import NetworkEdge, NetworkGraph, NetworkNode


class NetworkService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def build_graph(self, district: str | None = None, crime_type: str | None = None) -> NetworkGraph:
        statement = select(CrimeCase)
        if district:
            statement = statement.where(CrimeCase.district == district)
        if crime_type:
            statement = statement.where(CrimeCase.crime_type == crime_type)
        cases = list(self.db.scalars(statement.limit(250)).all())

        nodes: dict[str, NetworkNode] = {}
        edges: dict[str, NetworkEdge] = {}
        entity_occurrences: dict[str, list[tuple[str, CaseEntity]]] = defaultdict(list)

        for case in cases:
            case_node_id = f"case:{case.id}"
            nodes[case_node_id] = NetworkNode(
                id=case_node_id,
                label=case.fir_number,
                node_type="FIR",
                evidence_count=1,
            )
            for entity in case.entities:
                entity_key = entity.identifier or f"{entity.entity_type}:{entity.name}".lower()
                entity_node_id = f"entity:{entity_key}"
                existing = nodes.get(entity_node_id)
                nodes[entity_node_id] = NetworkNode(
                    id=entity_node_id,
                    label=entity.name,
                    node_type=entity.entity_type,
                    evidence_count=(existing.evidence_count + 1) if existing else 1,
                )
                edge_id = f"{case_node_id}->{entity_node_id}"
                edges[edge_id] = NetworkEdge(
                    id=edge_id,
                    source=case_node_id,
                    target=entity_node_id,
                    relationship_type=entity.role,
                    confidence_level="High",
                    evidence=[case.fir_number],
                )
                entity_occurrences[entity_key].append((case_node_id, entity))

        for entity_key, occurrences in entity_occurrences.items():
            if len(occurrences) < 2:
                continue
            entity_node_id = f"entity:{entity_key}"
            evidence = sorted({case_id.split(":", 1)[1] for case_id, _ in occurrences})
            for case_node_id, _ in occurrences:
                edge_id = f"{entity_node_id}->shared->{case_node_id}"
                if edge_id not in edges:
                    edges[edge_id] = NetworkEdge(
                        id=edge_id,
                        source=entity_node_id,
                        target=case_node_id,
                        relationship_type="Shared entity across FIRs",
                        confidence_level="Medium",
                        evidence=evidence,
                    )

        return NetworkGraph(nodes=list(nodes.values()), edges=list(edges.values()))
