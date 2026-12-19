def test_show_empty(db):
    assert db.get_tasks() == []


def test_show_tasks_ordered(db):
    db.add_task("first")
    db.add_task("second")
    assert db.get_tasks() == [(1, "first", False), (2, "second", False)]


def test_show_reflects_completion(db):
    tid = db.add_task("t")
    db.complete_task(tid)
    assert db.get_tasks() == [(tid, "t", True)]


def test_isolated_database(db):
    # Her test temiz bir veritabanıyla başlar, diğer testlerden veri gelmemeli.
    assert db.get_tasks() == []


def test_get_task_nonexistent(db):
    assert db.get_task(42) is None
