from dataclasses import dataclass
from enum import Enum
from .errors import IsADirectory, NotADirectory

class InodeType(Enum):
    FILE = "file"
    DIR = "dir"

@dataclass
class Inode:
    ino: int                            #Inode Number
    type: InodeType                     #FIle or Dir
    mode: int                           #Permission Bits
    uid: int                            #User ID
    gid: int                            #Group ID
    nlink: int                          #No of directory entries pointing to this inode
    mtime: int                          #last modified, ticks
    data: dict[str, int] | bytes        #dir : {name:ino}   file: raw bytes


    @property
    def size(self) -> int:
        return len(self.data)

    @property
    def is_dir(self) -> bool:
        return self.type is InodeType.DIR

    @property
    def is_file(self) -> bool:
        return self.type is InodeType.FILE

    @property
    def entries(self) -> dict[str,int]:
        if not isinstance(self.data, dict):
            raise NotADirectory(self.ino)
        return self.data

    @property
    def content(self) -> bytes:
        if not isinstance(self.data, bytes):
            raise IsADirectory(self.ino)
        return self.data


