from langgraph.graph import StateGraph, END

from app.agents.state import ComplaintState
from app.agents.nodes import (
    extract_node,
    risk_assessment_node,
    root_cause_node,
    capa_node,
    duplicate_check_node,
    completeness_node,
    summary_node,
    reply_node,
)

workflow = StateGraph(ComplaintState)

workflow.add_node("extract", extract_node)
workflow.add_node("risk_assessment", risk_assessment_node)
workflow.add_node("root_cause", root_cause_node)
workflow.add_node("capa", capa_node)
workflow.add_node("duplicate_check", duplicate_check_node)
workflow.add_node("completeness", completeness_node)
workflow.add_node("summary", summary_node)
workflow.add_node("reply", reply_node)

workflow.set_entry_point("extract")

# fan out from extract into four independent reasoning branches
workflow.add_edge("extract", "risk_assessment")
workflow.add_edge("extract", "root_cause")
workflow.add_edge("extract", "capa")
workflow.add_edge("extract", "duplicate_check")
workflow.add_edge("extract", "completeness")

# fan back in — summary only runs once all four branches finish
workflow.add_edge("risk_assessment", "summary")
workflow.add_edge("root_cause", "summary")
workflow.add_edge("capa", "summary")
workflow.add_edge("duplicate_check", "summary")
workflow.add_edge("completeness", "summary")

workflow.add_edge("summary", "reply")
workflow.add_edge("reply", END)

complaint_graph = workflow.compile()