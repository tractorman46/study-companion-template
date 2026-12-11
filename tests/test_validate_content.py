"""Validator checks from SPEC 9, on a small but complete content set."""

from __future__ import annotations

import json

import yaml

from app.content.validate import find_cycles, validate_all

from .conftest import write


def errors(root) -> list[str]:
    return [f"{f.where}: {f.message}" for f in validate_all(root).errors]


def edit_yaml(path, fn):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    fn(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def course(root):
    return root / "courses" / "testcourse"


def set_lesson_body(root, body: str, concept: str = "tc:sdf", slug: str = "sdf"):
    write(course(root) / "lessons" / f"{slug}.md", f"---\nconcept: {concept}\ntitle: T\n---\n{body}")


def test_fixture_is_valid(content_root):
    report = validate_all(content_root)
    assert report.ok, [f"{f.where}: {f.message}" for f in report.errors]


# --- cycle check ------------------------------------------------------------------


def test_find_cycles_unit():
    assert find_cycles({"a": ["b"], "b": ["c"], "c": []}) == []
    cycles = find_cycles({"a": ["b"], "b": ["c"], "c": ["a"], "d": ["a"]})
    assert len(cycles) == 1 and set(cycles[0]) == {"a", "b", "c"}
    assert find_cycles({"a": ["a"]}) == [["a", "a"]]
    two = find_cycles({"a": ["b"], "b": ["a"], "x": ["y"], "y": ["x"]})
    assert len(two) == 2


def test_cycle_in_graph_is_an_error(content_root):
    edit_yaml(course(content_root) / "graph.yaml",
              lambda g: g["concepts"][0]["prereqs"].append("tc:sdf"))  # returns <-> sdf
    errs = errors(content_root)
    assert any("prerequisite cycle" in e and "tc:returns" in e and "tc:sdf" in e for e in errs)


# --- undefined-term lint --------------------------------------------------------------


def test_term_from_unrelated_concept_is_an_error(content_root):
    set_lesson_body(content_root, "::: summary {#s}\nUses [[unrelated]].\n:::\n")
    errs = errors(content_root)
    assert any("undefined term [[unrelated]]" in e and "tc:other" in e for e in errs)


def test_term_from_own_concept_direct_and_transitive_prereqs_is_fine(content_root):
    # sdf (own), gross-return (direct prereq tc:returns), expectation (shared, transitive)
    set_lesson_body(content_root, "::: summary {#s}\n[[sdf]] [[gross-return]] [[expectation]]\n:::\n")
    assert errors(content_root) == []


def test_adding_the_prereq_fixes_the_lint(content_root):
    set_lesson_body(content_root, "::: summary {#s}\nUses [[unrelated]].\n:::\n")
    edit_yaml(course(content_root) / "graph.yaml",
              lambda g: g["concepts"][1]["prereqs"].append("tc:other"))
    assert errors(content_root) == []


def test_term_used_before_introduced_in_prereq_lesson(content_root):
    # A lesson for tc:returns may not use [[sdf]]: sdf builds on returns, not the reverse.
    set_lesson_body(content_root, "::: summary {#s}\n[[sdf]]\n:::\n", concept="tc:returns", slug="returns")
    assert any("undefined term [[sdf]]" in e for e in errors(content_root))


def test_terms_in_toggle_titles_are_linted(content_root):
    set_lesson_body(content_root, ":::: formal {#f source=general}\nx\n\n::: why Why [[unrelated]]?\ny\n:::\n::::\n")
    assert any("undefined term [[unrelated]]" in e for e in errors(content_root))


def test_unparsed_math_is_an_error(content_root):
    set_lesson_body(content_root, "::: summary {#s}\nso $x = $ 5.\n:::\n")
    assert any("unparsed math" in e for e in errors(content_root))


def test_unknown_term(content_root):
    set_lesson_body(content_root, "::: summary {#s}\n[[ghost]]\n:::\n")
    assert any("unknown glossary term [[ghost]]" in e for e in errors(content_root))


# --- graph rules ----------------------------------------------------------------------


def test_missing_prereq_source_and_weight_reason(content_root):
    def mutate(g):
        g["concepts"][2]["prereqs"] = ["tc:nonexistent"]
        g["concepts"][2]["sources"] = []
        g["concepts"][2]["weight_reason"] = ""
    edit_yaml(course(content_root) / "graph.yaml", mutate)
    errs = "\n".join(errors(content_root))
    assert "prerequisite 'tc:nonexistent' does not exist" in errs
    assert "'tc:other' has no sources" in errs
    assert "needs signals or a weight_reason" in errs


def test_unknown_signal_and_wrong_prefix(content_root):
    def mutate(g):
        g["concepts"][1]["signals"] = ["tc-s99"]
        g["concepts"][2]["id"] = "zz:other"
    edit_yaml(course(content_root) / "graph.yaml", mutate)
    errs = "\n".join(errors(content_root))
    assert "signal 'tc-s99' is not in course.yaml" in errs
    assert "must start with 'tc:'" in errs


def test_shared_cannot_depend_on_course(content_root):
    edit_yaml(content_root / "shared" / "graph.yaml",
              lambda g: g["concepts"][0].update(prereqs=["tc:returns"]))
    assert any("cannot depend on course concept" in e for e in errors(content_root))


def test_cited_page_out_of_range_and_missing_file(content_root):
    def mutate(g):
        g["concepts"][0]["sources"] = [{"file": "slides/L01.pdf", "pages": [9]}]
        g["concepts"][2]["sources"] = [{"file": "slides/missing.pdf", "pages": [1]}]
    edit_yaml(course(content_root) / "graph.yaml", mutate)
    errs = "\n".join(errors(content_root))
    assert "has 3 pages; cited page(s) [9] do not exist" in errs
    assert "cited file not found" in errs


def test_bad_yaml_is_reported_not_fatal(content_root):
    write(course(content_root) / "glossary.yaml", "- id: [unclosed\n")
    assert any("YAML syntax error" in e for e in errors(content_root))


# --- lessons ----------------------------------------------------------------------------


def test_uncited_content_block(content_root):
    set_lesson_body(content_root, "::: intuition {#b-int}\nNo source here.\n:::\n")
    assert any("cites no source" in e for e in errors(content_root))


def test_lesson_for_unknown_concept(content_root):
    set_lesson_body(content_root, "::: summary {#s}\nx\n:::\n", concept="tc:ghost", slug="ghost")
    assert any("'tc:ghost' is not in" in e for e in errors(content_root))


def test_duplicate_block_ids(content_root):
    set_lesson_body(content_root, "::: summary {#s}\na\n:::\n\n::: summary {#s}\nb\n:::\n")
    assert any("used twice" in e for e in errors(content_root))


# --- figures, items, generators, answers ---------------------------------------------------


def test_figure_rules(content_root):
    (course(content_root) / "figures" / "src" / "kernel.py").unlink()
    set_lesson_body(content_root, "::: visual {#v source=general}\n![x](figures/none.png)\n:::\n")
    errs = "\n".join(errors(content_root))
    assert "figure has no generating script" in errs
    assert "figure not found" in errs


def test_item_rules(content_root):
    write(course(content_root) / "items" / "sdf.yaml",
          "- id: tc:sdf/01\n  type: explain\n  prompt: p\n  answer: a\n")
    assert any("explain items need a rubric" in e for e in errors(content_root))


def test_generator_must_run_and_return_shape(content_root):
    write(course(content_root) / "figures" / "src" / "gen_price.py",
          "def generate(rng):\n    return {'answer': 1}\n")
    assert any("generator" in e and "prompt_vars" in e for e in errors(content_root))
    write(course(content_root) / "figures" / "src" / "gen_price.py",
          "def generate(rng):\n    raise ValueError('boom')\n")
    assert any("boom" in e for e in errors(content_root))


def test_comment_answers_must_match_comments(content_root):
    answers = course(content_root) / "answers"
    write(answers / "abc.md",
          "---\ncomment_id: abc\nlesson: tc:sdf\nblock: b-int\nanswered_at: 2026-10-03\naction: answered\n---\nHi\n")
    assert any("no comment event with id 'abc'" in e for e in errors(content_root))
    event = {"id": "abc", "ts": "2026-10-03T10:00:00+02:00", "device": "laptop", "type": "comment",
             "course": "testcourse", "lesson": "tc:sdf", "block": "b-int", "text": "Why?"}
    write(content_root / "state" / "events-laptop.jsonl", json.dumps(event) + "\n")
    assert errors(content_root) == []


# --- focus.yaml (core 80/20 lessons) ------------------------------------------------


def write_focus(root, ids: list[str]) -> None:
    core = "".join(f"  - {{id: \"{i}\", reason: \"Past exam Q1 (5 pts)\"}}\n" for i in ids)
    write(course(root) / "focus.yaml", f"assessed: 2026-10-11\nbasis: From the past exams.\ncore:\n{core}")


def test_focus_file_valid(content_root):
    write_focus(content_root, ["tc:sdf"])
    assert errors(content_root) == []


def test_focus_unknown_and_duplicate_concepts_are_errors(content_root):
    write_focus(content_root, ["tc:sdf", "tc:sdf", "tc:nope"])
    errs = errors(content_root)
    assert any("'tc:sdf' is listed twice" in e for e in errs)
    assert any("'tc:nope' is not in" in e for e in errs)


def test_focus_bad_schema_is_an_error(content_root):
    write(course(content_root) / "focus.yaml", "assessed: 2026-10-11\nbasis: x\ncore: []\n")
    assert any("focus.yaml" in e for e in errors(content_root))


def test_papers_digest_links_must_point_to_lessons(content_root):
    write(course(content_root) / "papers.md", "## Lecture 1\n\n[Lesson](/lessons/testcourse/sdf) · [Gone](/lessons/testcourse/nope)\n")
    errs = errors(content_root)
    assert any("missing lesson /lessons/testcourse/nope" in e for e in errs)
    assert not any("/lessons/testcourse/sdf" in e for e in errs)


def test_course_without_any_pdfs_only_warns(content_root):
    for pdf in (course(content_root) / "sources").rglob("*.pdf"):
        pdf.unlink()
    assert not any("cited file not found" in e for e in errors(content_root))
