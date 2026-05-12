"""
Unit tests for GradeTracker (assignment1.py).
"""
import pytest

from assignment1 import GradeTracker


@pytest.fixture
def tracker():
    return GradeTracker()


@pytest.fixture
def populated_tracker():
    t = GradeTracker()
    t.add_student("Alice")
    t.add_student("Bob")
    t.add_student("Charlie")
    t.record_grade("Alice", "Math", 90)
    t.record_grade("Alice", "Science", 80)
    t.record_grade("Bob", "Math", 50)
    t.record_grade("Bob", "Science", 55)
    t.record_grade("Charlie", "Math", 70)
    return t


# ---------------------------------------------------------------------------
# __init__
# ---------------------------------------------------------------------------
class TestInit:
    def test_new_tracker_has_no_students(self, tracker):
        assert tracker._students == {}

    def test_each_instance_is_independent(self):
        a = GradeTracker()
        b = GradeTracker()
        a.add_student("Alice")
        assert "Alice" not in b._students


# ---------------------------------------------------------------------------
# add_student
# ---------------------------------------------------------------------------
class TestAddStudent:
    def test_add_single_student(self, tracker):
        tracker.add_student("Alice")
        assert "Alice" in tracker._students
        assert tracker._students["Alice"] == []

    def test_add_multiple_students(self, tracker):
        tracker.add_student("Alice")
        tracker.add_student("Bob")
        tracker.add_student("Charlie")
        assert set(tracker._students.keys()) == {"Alice", "Bob", "Charlie"}

    def test_add_duplicate_student_raises(self, tracker):
        tracker.add_student("Alice")
        with pytest.raises(ValueError, match="Student 'Alice' already exists"):
            tracker.add_student("Alice")

    def test_names_are_case_sensitive(self, tracker):
        tracker.add_student("alice")
        tracker.add_student("Alice")
        assert "alice" in tracker._students
        assert "Alice" in tracker._students

    def test_add_empty_string_name(self, tracker):
        tracker.add_student("")
        assert "" in tracker._students

    def test_add_student_with_whitespace(self, tracker):
        tracker.add_student("  Alice  ")
        assert "  Alice  " in tracker._students

    def test_add_unicode_name(self, tracker):
        tracker.add_student("Renée")
        tracker.add_student("张伟")
        assert "Renée" in tracker._students
        assert "张伟" in tracker._students


# ---------------------------------------------------------------------------
# record_grade
# ---------------------------------------------------------------------------
class TestRecordGrade:
    def test_record_single_grade(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 85)
        assert tracker._students["Alice"] == [("Math", 85)]

    def test_record_multiple_grades_same_subject(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 80)
        tracker.record_grade("Alice", "Math", 90)
        assert tracker._students["Alice"] == [("Math", 80), ("Math", 90)]

    def test_record_multiple_grades_different_subjects(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 80)
        tracker.record_grade("Alice", "Science", 90)
        tracker.record_grade("Alice", "History", 70)
        assert len(tracker._students["Alice"]) == 3

    def test_record_grade_unknown_student_raises(self, tracker):
        with pytest.raises(ValueError, match="Student 'Ghost' not found"):
            tracker.record_grade("Ghost", "Math", 80)

    def test_record_grade_score_below_zero_raises(self, tracker):
        tracker.add_student("Alice")
        with pytest.raises(ValueError, match="Score must be between 0 and 100"):
            tracker.record_grade("Alice", "Math", -1)

    def test_record_grade_score_above_100_raises(self, tracker):
        tracker.add_student("Alice")
        with pytest.raises(ValueError, match="Score must be between 0 and 100"):
            tracker.record_grade("Alice", "Math", 101)

    def test_record_grade_boundary_zero(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 0)
        assert tracker._students["Alice"] == [("Math", 0)]

    def test_record_grade_boundary_one_hundred(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 100)
        assert tracker._students["Alice"] == [("Math", 100)]

    def test_record_grade_accepts_float(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 87.5)
        assert tracker._students["Alice"] == [("Math", 87.5)]

    def test_record_grade_error_message_includes_score(self, tracker):
        tracker.add_student("Alice")
        with pytest.raises(ValueError, match="got 150"):
            tracker.record_grade("Alice", "Math", 150)


# ---------------------------------------------------------------------------
# get_average
# ---------------------------------------------------------------------------
class TestGetAverage:
    def test_average_single_grade(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 85)
        assert tracker.get_average("Alice") == 85

    def test_average_multiple_grades(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 80)
        tracker.record_grade("Alice", "Science", 90)
        tracker.record_grade("Alice", "History", 70)
        assert tracker.get_average("Alice") == 80

    def test_average_with_floats(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 87.5)
        tracker.record_grade("Alice", "Science", 92.5)
        assert tracker.get_average("Alice") == 90.0

    def test_average_unknown_student_raises(self, tracker):
        with pytest.raises(ValueError, match="Student 'Ghost' not found"):
            tracker.get_average("Ghost")

    def test_average_no_grades_raises(self, tracker):
        tracker.add_student("Alice")
        with pytest.raises(ValueError, match="has no grades recorded"):
            tracker.get_average("Alice")

    def test_average_returns_float(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 80)
        tracker.record_grade("Alice", "Science", 81)
        result = tracker.get_average("Alice")
        assert isinstance(result, float)
        assert result == pytest.approx(80.5)

    def test_average_all_zeros(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 0)
        tracker.record_grade("Alice", "Science", 0)
        assert tracker.get_average("Alice") == 0

    def test_average_all_perfect(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 100)
        tracker.record_grade("Alice", "Science", 100)
        assert tracker.get_average("Alice") == 100


# ---------------------------------------------------------------------------
# get_top_student
# ---------------------------------------------------------------------------
class TestGetTopStudent:
    def test_top_student_basic(self, populated_tracker):
        # Alice avg = 85, Bob avg = 52.5, Charlie avg = 70
        assert populated_tracker.get_top_student() == "Alice"

    def test_top_student_single_student(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 50)
        assert tracker.get_top_student() == "Alice"

    def test_top_student_empty_tracker_raises(self, tracker):
        with pytest.raises(ValueError, match="No students in tracker"):
            tracker.get_top_student()

    def test_top_student_no_grades_anywhere_raises(self, tracker):
        tracker.add_student("Alice")
        tracker.add_student("Bob")
        with pytest.raises(ValueError, match="No students have grades recorded"):
            tracker.get_top_student()

    def test_top_student_skips_those_without_grades(self, tracker):
        tracker.add_student("Alice")
        tracker.add_student("Bob")
        tracker.record_grade("Bob", "Math", 60)
        assert tracker.get_top_student() == "Bob"

    def test_top_student_tie_returns_first_seen(self, tracker):
        tracker.add_student("Alice")
        tracker.add_student("Bob")
        tracker.record_grade("Alice", "Math", 90)
        tracker.record_grade("Bob", "Math", 90)
        # On a tie, the first-encountered name wins (strict >)
        assert tracker.get_top_student() == "Alice"

    def test_top_student_with_zero_average(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 0)
        assert tracker.get_top_student() == "Alice"


# ---------------------------------------------------------------------------
# get_failing_students
# ---------------------------------------------------------------------------
class TestGetFailingStudents:
    def test_failing_students_default_threshold(self, populated_tracker):
        # Bob avg = 52.5 < 60
        assert populated_tracker.get_failing_students() == ["Bob"]

    def test_failing_students_custom_threshold(self, populated_tracker):
        # threshold 75: Bob (52.5) and Charlie (70) fail; Alice (85) passes
        assert populated_tracker.get_failing_students(threshold=75) == ["Bob", "Charlie"]

    def test_no_failing_students(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 95)
        assert tracker.get_failing_students() == []

    def test_all_failing(self, tracker):
        tracker.add_student("Alice")
        tracker.add_student("Bob")
        tracker.record_grade("Alice", "Math", 30)
        tracker.record_grade("Bob", "Math", 40)
        assert set(tracker.get_failing_students()) == {"Alice", "Bob"}

    def test_threshold_exact_match_not_failing(self, tracker):
        tracker.add_student("Alice")
        tracker.record_grade("Alice", "Math", 60)
        # threshold uses strict <, so 60 is NOT failing
        assert tracker.get_failing_students() == []

    def test_failing_students_skip_no_grades(self, tracker):
        tracker.add_student("Alice")  # no grades — should be skipped
        tracker.add_student("Bob")
        tracker.record_grade("Bob", "Math", 30)
        assert tracker.get_failing_students() == ["Bob"]

    def test_failing_students_empty_tracker(self, tracker):
        assert tracker.get_failing_students() == []

    def test_failing_students_threshold_zero(self, populated_tracker):
        # No average can be < 0 (scores are 0-100)
        assert populated_tracker.get_failing_students(threshold=0) == []

    def test_failing_students_threshold_above_max(self, populated_tracker):
        # All non-empty students fail at threshold 101
        result = populated_tracker.get_failing_students(threshold=101)
        assert set(result) == {"Alice", "Bob", "Charlie"}

    def test_failing_students_returns_list(self, tracker):
        assert isinstance(tracker.get_failing_students(), list)


# ---------------------------------------------------------------------------
# Integration
# ---------------------------------------------------------------------------
class TestIntegration:
    def test_full_workflow(self, tracker):
        tracker.add_student("Alice")
        tracker.add_student("Bob")
        tracker.record_grade("Alice", "Math", 90)
        tracker.record_grade("Alice", "Science", 95)
        tracker.record_grade("Bob", "Math", 50)

        assert tracker.get_average("Alice") == 92.5
        assert tracker.get_average("Bob") == 50
        assert tracker.get_top_student() == "Alice"
        assert tracker.get_failing_students() == ["Bob"]

    def test_grades_preserved_in_insertion_order(self, tracker):
        tracker.add_student("Alice")
        subjects = ["Math", "Science", "History", "Art"]
        for i, subj in enumerate(subjects):
            tracker.record_grade("Alice", subj, 70 + i)
        assert [s for s, _ in tracker._students["Alice"]] == subjects
