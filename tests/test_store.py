import pytest

from cyberverse.fs.errors import NoSuchInode, NotFound
from cyberverse.fs.inode import InodeType
from cyberverse.fs.store import ROOT_INO, Store

@pytest.fixture
def store() -> Store:
    return Store.new()

def test_root_exists_and_is_a_directory(store: Store) -> None:
    root = store.get(ROOT_INO)
    assert root.is_dir
    assert root.type is InodeType.DIR

def test_root_dot_and_dotdot_point_to_root(store: Store) -> None:
    assert store.lookup(ROOT_INO, ".") == ROOT_INO
    assert store.lookup(ROOT_INO, "..") == ROOT_INO

def test_root_nlink_is_two(store: Store) -> None:
    assert store.get(ROOT_INO).nlink == 2

def test_list_entries_of_new_root(store: Store) -> None:
    assert store.list_entries(ROOT_INO) == [(".", ROOT_INO), ("..", ROOT_INO)]

def test_get_unknown_inode_raises(store: Store) -> None:
    with pytest.raises(NoSuchInode):
        store.get(999)

def test_lookup_missing_name_raises(store: Store) -> None:
    with pytest.raises(NotFound):
        store.lookup(ROOT_INO, "nope")
