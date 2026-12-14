"""The encryption key: where it comes from, and what it costs when it is lost."""

import os
import stat

from app.photos import _key, folder, seal, unseal


def test_key_from_env_writes_no_key_file():
    """KHATA_KEY wins, and the key is not also written to disk beside the photos."""
    os.environ["KHATA_KEY"] = "env-key-for-this-test-0123456789"
    try:
        assert _key() == b"env-key-for-this-test-0123456789"
        assert not (folder() / ".key").exists()
    finally:
        del os.environ["KHATA_KEY"]


def test_key_file_is_owner_only_and_reused():
    """Without KHATA_KEY, one key is generated, readable only by this user, and reused."""
    first = _key()
    path = folder() / ".key"
    assert path.is_file()
    assert first == path.read_bytes()
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert _key() == first
    assert unseal(seal(b"a photo")) == b"a photo"
