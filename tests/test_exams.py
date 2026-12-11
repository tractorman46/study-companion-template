"""Exam Centre: mock exam schema, validator checks, events and the take/submit/mark flow."""

from __future__ import annotations

import re
import textwrap

import pytest
from fastapi.testclient import TestClient

from app.content.validate import validate_all
from app.main import create_app
from app.state.events import load_state, new_event, replay, parse_event

from .conftest import write

MOCK = textwrap.dedent(
    """\
    title: Mock 1
    minutes: 30
    fictional: true
    instructions: "All scenarios are fictional."
    formula_sheet: "$p = E[mx]$"
    questions:
      - id: Q1
        title: True/False
        parts:
          - id: a
            points: 5
            prompt: "Prices are $E[mx]$."
            answer: "True."
            rubric: ["Verdict true"]
            sources: [{file: slides/L01.pdf, pages: [2]}]
          - id: b
            points: 5
            prompt: "Statement b."
            answer: "False."
            sources: [{file: slides/L01.pdf, pages: [1]}]
      - id: Q2
        title: Calculation
        intro: "| a | b |\\n|---|---|\\n| 1 | 2 |"
        parts:
          - id: "1"
            points: 10
            prompt: "Compute."
            answer: "42."
            sources: [{file: slides/L01.pdf, pages: [3]}]
    """
)


def mock_path(root):
    return root / "courses" / "testcourse" / "mocks" / "mock-1.yaml"


@pytest.fixture
def mock_root(content_root):
    write(mock_path(content_root), MOCK)
    return content_root


@pytest.fixture
def client(mock_root):
    c = TestClient(create_app(mock_root))
    c.post("/setup", data={"name": "laptop"})
    return c


def errors(root) -> list[str]:
    return [f"{f.where}: {f.message}" for f in validate_all(root).errors]


def test_valid_mock_passes_validator(mock_root):
    assert errors(mock_root) == []


def test_validator_catches_missing_sources_bad_pages_and_unlabelled_fiction(mock_root):
    text = MOCK.replace("sources: [{file: slides/L01.pdf, pages: [1]}]", "sources: []")
    text = text.replace("pages: [3]", "pages: [99]")
    text = text.replace("All scenarios are fictional.", "Good luck.")
    write(mock_path(mock_root), text)
    errs = "\n".join(errors(mock_root))
    assert "Q1b: no sources" in errs
    assert "cited page(s) [99]" in errs
    assert "do not tell the user the scenarios are fictional" in errs


def test_schema_errors_are_reported_not_raised(mock_root):
    write(mock_path(mock_root), MOCK.replace("id: b", "id: a"))
    errs = "\n".join(errors(mock_root))
    assert "duplicate question/part ids" in errs and "mocks/mock-1.yaml" in errs


def test_exam_events_replay_latest_grade_wins():
    sub = new_event("exam_submitted", "laptop", course="c", exam="m", started="2026-10-04T10:00:00+02:00",
                    duration_s=600, answers={"Q1a": "x"})
    g1 = new_event("exam_graded", "laptop", attempt_id=sub["id"], scores={"Q1a": 2})
    g2 = new_event("exam_graded", "laptop", attempt_id=sub["id"], scores={"Q1a": 4})
    g2["ts"] = "2999-01-01T00:00:00+00:00"
    state = replay([parse_event(e) for e in (g2, sub, g1)])
    assert list(state.exam_attempts) == [sub["id"]]
    assert state.exam_grades[sub["id"]].scores == {"Q1a": 4}


def test_take_submit_and_mark(client, mock_root):
    r = client.get("/exams")
    assert r.status_code == 200 and "Mock 1" in r.text and "/build-mock" not in r.text

    r = client.get("/exams/testcourse/mock-1")
    assert r.status_code == 200 and "30 minutes" in r.text and "20 points" in r.text

    r = client.get("/exams/testcourse/mock-1/take")
    assert r.status_code == 200
    assert 'name="ans_Q1a"' in r.text and 'name="ans_Q21"' in r.text
    assert "True." not in r.text  # model answers stay hidden while taking the exam

    r = client.post("/exams/testcourse/mock-1/submit",
                    data={"started": "2026-10-04T10:00:00+00:00", "ans_Q1a": "true, because", "timed_out": "1"},
                    follow_redirects=False)
    assert r.status_code == 303
    attempt_id = re.search(r"/exams/attempt/([0-9a-f-]+)", r.headers["location"]).group(1)
    st = load_state(mock_root / "state")[0]
    a = st.exam_attempts[attempt_id]
    assert a.answers == {"Q1a": "true, because", "Q1b": "", "Q21": ""} and a.timed_out

    r = client.get(f"/exams/attempt/{attempt_id}")
    assert "True." in r.text and "true, because" in r.text and "Not marked yet" in r.text

    # scores are clamped to the part's points
    r = client.post(f"/exams/attempt/{attempt_id}/grade",
                    data={"score_Q1a": "4.5", "score_Q1b": "9", "score_Q21": "-3"})
    assert "Marks saved: 9.5 / 20" in r.text
    assert load_state(mock_root / "state")[0].exam_grades[attempt_id].scores == {"Q1a": 4.5, "Q1b": 5, "Q21": 0}


def test_unknown_mock_and_attempt_redirect(client):
    assert "no mock exam" in client.get("/exams/testcourse/nope").text
    assert "attempt not found" in client.get("/exams/attempt/nope").text


def test_broken_mock_shows_error_on_exam_centre(client, mock_root):
    write(mock_path(mock_root), "title: [unclosed")
    r = client.get("/exams")
    assert r.status_code == 200 and "mocks/mock-1.yaml" in r.text
