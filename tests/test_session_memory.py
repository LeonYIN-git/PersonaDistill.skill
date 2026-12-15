from personadistill.runtime.context_builder import context, respond
from personadistill.runtime.session_manager import Session
from personadistill.validation.package import validate


def test_isolation(skill):
    session = Session(skill)
    respond(skill, "建筑", session=session)
    assert len(session.turns) == 2 and not (skill.parent / "sessions").exists()
    saved = Session(skill, True)
    saved.add("临时指令")
    saved.add("仅反馈", True)
    again = Session(skill, True)
    assert again.feedback == ["仅反馈"] and again.turns == ["临时指令"]
    payload = context(skill, "建筑", session=again)
    assert "仅反馈" not in str(payload) and "临时指令" not in str(payload["historical_evidence"])
    assert validate(skill)["valid"]
