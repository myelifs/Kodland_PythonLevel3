import pytest


def test_add_task_returns_id(db):
    assert db.add_task("first_task") == 1
    assert db.get_tasks() == [(1, "first_task", False)]


def test_add_multiple_tasks_increments_id(db):
    a = db.add_task("a")
    b = db.add_task("b")
    assert b == a + 1


def test_add_task_strips_whitespace(db):
    tid = db.add_task("  hello  ")
    assert db.get_task(tid)[1] == "hello"


@pytest.mark.parametrize("bad", ["", "   ", None])
def test_add_task_empty_description_raises(db, bad):
    with pytest.raises(ValueError):
        db.add_task(bad)
    assert db.get_tasks() == []
