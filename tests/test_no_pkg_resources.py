import inspect

import mini_version_app.versioning as versioning


def test_does_not_import_pkg_resources():
    source = inspect.getsource(versioning)
    assert "pkg_resources" not in source
