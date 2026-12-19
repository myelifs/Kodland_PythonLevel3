def test_delete_existing_task(db):
    tid = db.add_task("to delete")
    assert db.delete_task(tid) is True
    assert db.get_task(tid) is None


def test_delete_only_target(db):
    a = db.add_task("a")
    b = db.add_task("b")
    db.delete_task(a)
    assert [t[0] for t in db.get_tasks()] == [b]


def test_delete_nonexistent_task(db):
    assert db.delete_task(999) is False


def test_delete_twice(db):
    tid = db.add_task("x")
    assert db.delete_task(tid) is True
    assert db.delete_task(tid) is False
