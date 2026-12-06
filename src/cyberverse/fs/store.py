from typing import Self

from .errors import NoSuchInode, NotFound, InvalidName
from .inode import Inode, InodeType

ROOT_INO = 0


def _validate_name(name: str) -> None:
    invalid_char = ('-','\\','/', '`','~','$')
    if not name:
        raise InvalidName("Empty Name")
    if any(char in name for char in invalid_char):
        raise InvalidName(name)
    if not name or name in {".", ".."}:
        raise InvalidName(name)

class Store:
    def __init__(
        self,
        inodes: dict[int, Inode],
        next_ino: int,
        free_inos: list[int]
        ) -> None:
        self.inodes = inodes
        self.next_ino = next_ino
        self.free_inos = free_inos

    @classmethod
    def new(cls, now: int = 0) -> Self: #New Store with Root Directory
        root = Inode(
                ino=ROOT_INO,
                type=InodeType.DIR,
                mode=0o755,
                uid=0,
                gid=0,
                nlink=2,
                mtime=now,
                data={".": ROOT_INO, "..": ROOT_INO},
                )
        return cls(inodes={ROOT_INO: root}, next_ino=ROOT_INO + 1, free_inos=[])

    def _allocate_ino(self) -> int:
        if not self.free_inos:
            ino = self.next_ino
            self.next_ino += 1
            return ino
        else:
            return self.free_inos.pop()
    
    def _release_ino(self, ino: int) -> None:
        if ino == self.next_ino - 1:
            self.next_ino -= 1

        else:
            self.free_inos.append(ino)

    def _add_entry(self, ino: int, parent: int, name: str, now: int) -> None:
        child_inode = self.get(ino)
        parent_inode = self.get(parent)

        parent_inode.data[name] = ino
        parent_inode.mtime = now

        if child_inode.is_dir:
            parent_inode.nlink += 1

    def _remove_entry(self, ino:int, parent: int, name: str, now: int):
        parent_inode = self.get(parent)
        child_inode = self.get(ino)

        del parent_inode.data[name]
        parent_inode.mtime = now

        if child_inode.is_dir:
            parent_inode.nlink -= 1 
        


    def get(self, ino: int) -> Inode:
        inode = self.inodes.get(ino)
        if inode is None:
            raise NoSuchInode
        return inode

    def lookup(self, dir_ino: int, name: str) -> int: #Get the inode number of the name in the directory 
        entries = self.get(dir_ino).entries
        if name not in entries:
            raise NotFound(name)
        return entries[name]

    def list_entries(self, dir_ino: int) -> list[tuple[str, int]]: #Return every name:ino in the dir_ino
        return sorted(self.get(dir_ino).entries.items())
    

