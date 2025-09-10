from typing import Any, Dict, List


def plan(topic: str) -> Dict[str, Any]:
    return {
        "success_criteria": ["accurate", "cited", "1000-1500 words"],
        "subtasks": ["research", "outline", "draft", "critique", "revise"],
    }

def research(topic: str) -> Dict[str, Any]:
    # TODO: implement real web search + notes retrieval (RAG)
    return {"notes": [f"Placeholder research for: {topic}"]}

def outline(notes: List[str]) -> Dict[str, Any]:
    return {"sections": ["Intro", "Key Points", "Case Studies", "How-To", "Conclusion"]}

def write(outline_data: Dict[str, Any]) -> Dict[str, Any]:
    # TODO: implement a real writer agent
    return {"draft": "Draft goes here..."}

def critique(draft: str) -> Dict[str, Any]:
    # TODO: implement a real critic agent
    return {"issues": [], "ok": True}

def revise(draft: str, critique_data: Dict[str, Any]) -> Dict[str, Any]:
    # TODO: implement a real reviser agent
    return {"final": draft}

def run_pipeline(topic: str) -> Dict[str, Any]:
    p = plan(topic)
    r = research(topic)
    o = outline(r["notes"])
    d = write(o)
    c = critique(d["draft"])
    f = revise(d["draft"], c)
    return {"topic": topic, "plan": p, "notes": r, "outline": o, "final": f}
