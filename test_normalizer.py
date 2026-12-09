
import pytest

from src.matcher.taxonomy.normalizer import extract_skills


def test_basic_skill_extraction():
    result = extract_skills("Python, NodeJS and sklearn")
    assert result["canonical_skills"] == [
        "nodejs", "python", "scikit-learn"
    ]


def test_python_aliases():
    result = extract_skills("Python3 and py")
    assert result["canonical_skills"] == ["python"]


def test_duplicate_skills():
    result = extract_skills("Python, python, PYTHON3")
    assert result["canonical_skills"] == ["python"]


def test_empty_text():
    result = extract_skills("")
    assert result == {
        "canonical_skills": [],
        "matched_aliases": []
    }


def test_whitespace_text():
    result = extract_skills("   ")
    assert result["canonical_skills"] == []


def test_none_input():
    with pytest.raises(TypeError):
        extract_skills(None)


def test_non_string_input():
    with pytest.raises(TypeError):
        extract_skills(123)


def test_go_does_not_match_google():
    result = extract_skills("Google Sheets and good leadership")
    assert "go" not in result["canonical_skills"]


def test_go_matches_standalone():
    result = extract_skills("I develop applications using Go.")
    assert "go" in result["canonical_skills"]


def test_r_does_not_match_react():
    result = extract_skills("I have experience with React.")
    assert "r" not in result["canonical_skills"]


def test_r_matches_standalone():
    result = extract_skills("I use R language for statistics.")
    assert "r" in result["canonical_skills"]


def test_cpp_punctuation():
    result = extract_skills("Experience: C++, Python.")
    assert "cpp" in result["canonical_skills"]


def test_csharp_punctuation():
    result = extract_skills("Experience with C# development.")
    assert "csharp" in result["canonical_skills"]


def test_dotnet_punctuation():
    result = extract_skills("Experience with .NET development.")
    assert "dotnet" in result["canonical_skills"]


def test_nodejs_punctuation():
    result = extract_skills("Node.js, NodeJS!")
    assert "nodejs" in result["canonical_skills"]


def test_vue_aliases():
    result = extract_skills("Vue 3 and Vue.js")
    assert "vue" in result["canonical_skills"]


def test_java_does_not_match_javascript():
    result = extract_skills("I develop using JavaScript.")
    assert "java" not in result["canonical_skills"]


def test_canonical_skills_are_sorted():
    result = extract_skills("Python, Docker, React, SQL")
    assert result["canonical_skills"] == sorted(
        result["canonical_skills"]
    )


def test_matched_aliases_preserve_original_text():
    result = extract_skills("PYTHON and NodeJS")
    assert "PYTHON" in result["matched_aliases"]
    assert "NodeJS" in result["matched_aliases"]
