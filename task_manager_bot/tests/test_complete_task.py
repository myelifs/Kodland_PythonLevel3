def test_complete_task(db):
    tid = db.add_task("t")
    assert db.complete_task(tid) is True
    assert db.get_task(tid)[2] is True


def test_complete_does_not_affect_others(db):
    a = db.add_task("a")
    b = db.add_task("b")
    db.complete_task(a)
    assert db.get_task(b)[2] is False


def test_complete_nonexistent(db):
    assert db.complete_task(123) is False


def test_complete_twice_is_idempotent(db):
    tid = db.add_task("t")
    db.complete_task(tid)
    assert db.complete_task(tid) is True
    assert db.get_task(tid)[2] is True
