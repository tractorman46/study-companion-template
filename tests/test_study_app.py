"""Phase 3 pages: item flow, lesson done, comments with answers, review page."""

from __future__ import annotations

import re

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.state.events import load_state

from .conftest import write


@pytest.fixture
def client(content_root):
    c = TestClient(create_app(content_root))
    c.post("/setup", data={"name": "laptop"})
    return c


def events(root):
    return load_state(root / "state")[0]


def test_item_flow_rubric_and_direct(client, content_root):
    r = client.get("/item/testcourse/tc:sdf/01")
    assert r.status_code == 200
    html = r.text
    # confidence comes before the reveal, and the answer starts hidden
    assert html.index('name="confidence"') < html.index('id="reveal-btn"') < html.index('id="reveal-area" hidden')
    assert 'name="rubric"' in html

    # confidence is required
    r = client.post("/item/testcourse/tc:sdf/01", data={"rubric": ["0"], "duration_s": "20"})
    assert "choose your confidence" in r.text
    assert events(content_root).reviews == []

    r = client.post("/item/testcourse/tc:sdf/01", data={"confidence": "2", "rubric": ["0", "1"], "duration_s": "20"})
    assert r.status_code == 200 and "Saved: Good" in r.text
    e = events(content_root).reviews[0]
    assert e.rating == 3 and e.rubric_hits == [0, 1] and e.item_type == "explain" and e.confidence == 2

    r = client.post("/item/testcourse/tc:sdf/01", data={"confidence": "1", "rubric": ["1"], "duration_s": "20"})
    assert "Saved: Hard" in r.text  # 1 of 2 = 0.5 -> Hard


def test_generator_item_gets_fresh_numbers_and_stores_seed(client, content_root):
    a = client.get("/item/testcourse/tc:sdf/02?seed=1").text
    b = client.get("/item/testcourse/tc:sdf/02?seed=2").text
    assert "{{x}}" not in a and "Price a payoff of" in a
    pa = re.search(r"Price a payoff of (\d+)", a).group(1)
    pb = re.search(r"Price a payoff of (\d+)", b).group(1)
    assert client.get("/item/testcourse/tc:sdf/02?seed=1").text.count(f"of {pa}") >= 1
    assert pa != pb or a != b
    client.post("/item/testcourse/tc:sdf/02", data={"confidence": "3", "rating": "4", "seed": "1", "duration_s": "5"})
    e = events(content_root).reviews[-1]
    assert e.seed == 1 and e.stage == "solo" and e.rating == 4


def test_lesson_done_and_review_page(client, content_root):
    html = client.get("/lessons/testcourse/sdf").text
    assert 'data-mark="1"' in html  # check answers can be marked
    assert "lesson-done-form" in html
    assert "New items" in client.get("/review").text
    assert "tc:sdf/01" not in client.get("/review").text  # lesson not done yet

    r = client.post("/lessons/testcourse/sdf/done", data={"check_correct": "1", "check_total": "1", "duration_s": "900"})
    assert "Lesson marked done (1/1 checks)" in r.text
    assert events(content_root).lessons_done["tc:sdf"].duration_s == 900
    review = client.get("/review").text
    assert "tc:sdf/01" in review and "tc:sdf/02" not in review  # calc starts at the worked stage
    page = client.get("/c/testcourse").text
    assert "not started" in page and "%" in page


def test_comment_lifecycle(client, content_root):
    html = client.get("/lessons/testcourse/sdf").text
    assert 'class="btn small-btn comment-btn" data-block="b-int"' in html

    r = client.post("/comments", data={"course": "testcourse", "lesson": "tc:sdf", "block": "b-int",
                                       "text": "Why is m higher in recessions?"}, headers={"HX-Request": "true"})
    assert r.status_code == 200 and "awaiting answer" in r.text
    cid = next(iter(events(content_root).comments))
    page = client.get("/comments").text
    assert "Why is m higher in recessions?" in page and "Waiting for an answer" in page

    # Claude Code answers it (what /answer-comments writes):
    write(content_root / "courses" / "testcourse" / "answers" / f"{cid}.md",
          f"---\ncomment_id: {cid}\nlesson: tc:sdf\nblock: b-int\nanswered_at: 2026-10-04\naction: answered\n---\n"
          "Because marginal utility is high when consumption is low: $m$ rises.\n")
    lesson = client.get("/lessons/testcourse/sdf").text
    assert "Because marginal utility" in lesson and "Mark as read" in lesson
    assert '<span class="math inline">m</span>' in lesson

    r = client.post(f"/comments/{cid}/close", data={"back": "/comments"})
    assert "Marked as read" in r.text
    assert cid in events(content_root).closed_comments
    assert "Mark as read" not in client.get("/lessons/testcourse/sdf").text


def test_empty_comment_rejected(client, content_root):
    r = client.post("/comments", data={"course": "testcourse", "lesson": "tc:sdf", "block": "b-int", "text": "  "})
    assert "empty comment" in r.text and not events(content_root).comments


def test_practice_page(client):
    r = client.get("/practice/testcourse/sdf")
    assert r.status_code == 200 and "tc:sdf/01" in r.text and "calculation stage" in r.text


def test_unknown_item_redirects(client):
    r = client.get("/item/testcourse/tc:sdf/99", follow_redirects=False)
    assert r.status_code == 303


def test_focus_core_lessons_highlighted_and_listed(client, content_root):
    write(content_root / "courses" / "testcourse" / "focus.yaml",
          "assessed: 2026-10-11\nbasis: From the sample exam.\ncore:\n"
          "  - {id: tc:sdf, reason: \"Sample Q2 (15 pts) prices a payoff.\"}\n")
    page = client.get("/c/testcourse").text
    assert "Core 80/20" in page and 'class="concept-row core"' in page
    assert "Sample Q2 (15 pts) prices a payoff." in page
    assert "<code>tc:other</code>" in page
    only = client.get("/c/testcourse?core=1").text
    assert "<code>tc:sdf</code>" in only and "<code>tc:other</code>" not in only
    focus = client.get("/focus").text
    assert "Test Course" in focus and "Sample Q2 (15 pts)" in focus and "From the sample exam." in focus


def test_focus_next_button_walks_core_lessons(client, content_root):
    course = content_root / "courses" / "testcourse"
    write(course / "lessons" / "other.md", (course / "lessons" / "sdf.md").read_text(encoding="utf-8"))
    write(course / "focus.yaml", "assessed: 2026-10-11\nbasis: Exam.\ncore:\n"
          "  - {id: tc:sdf, reason: a}\n  - {id: tc:other, reason: b}\n")
    assert "/lessons/testcourse/sdf?focus=1" in client.get("/focus").text
    page = client.get("/lessons/testcourse/sdf?focus=1").text
    assert "Done · next focus lesson" in page and 'value="/lessons/testcourse/other?focus=1"' in page
    last = client.get("/lessons/testcourse/other?focus=1").text
    assert 'name="next" value="/focus"' in last
    r = client.post("/lessons/testcourse/sdf/done", data={"next": "/lessons/testcourse/other?focus=1"},
                    follow_redirects=False)
    assert r.headers["location"].startswith("/lessons/testcourse/other?focus=1")
    assert "next focus lesson" not in client.get("/lessons/testcourse/sdf").text
    # started from the course page: stays in the course and ends on its core list
    assert "/lessons/testcourse/sdf?focus=testcourse" in client.get("/c/testcourse?core=1").text
    assert 'value="/lessons/testcourse/other?focus=testcourse"' in client.get("/lessons/testcourse/sdf?focus=testcourse").text
    assert 'name="next" value="/c/testcourse?core=1"' in client.get("/lessons/testcourse/other?focus=testcourse").text


def test_focus_page_without_focus_files(client):
    page = client.get("/focus")
    assert page.status_code == 200 and "No course has a focus list yet" in page.text
    assert "Core 80/20" not in client.get("/c/testcourse").text


def test_papers_page(client, content_root):
    assert "/c/testcourse/papers" not in client.get("/c/testcourse").text  # no papers.md yet
    write(content_root / "courses" / "testcourse" / "papers.md",
          "## Lecture 1: Intro\n\n### Some (2020)\n\n**Main findings.**\n- A finding with $x^2$.\n\n## Lecture 2: More\n")
    assert "/c/testcourse/papers" in client.get("/c/testcourse").text
    html = client.get("/c/testcourse/papers").text
    assert 'id="sec-0"' in html and 'href="#sec-1"' in html and "A finding" in html


def test_glossary_page(client):
    assert "/c/testcourse/glossary" in client.get("/c/testcourse").text
    key = client.get("/c/testcourse/glossary").text  # default: key terms (weight-3 concepts) only
    assert "Stochastic discount factor" in key and "Gross return" not in key
    full = client.get("/c/testcourse/glossary?all=1").text
    assert "Gross return" in full and "Unrelated term" in full and "badge-core" in full
