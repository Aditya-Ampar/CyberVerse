class FileSystemError(Exception):
    pass

class NoSuchInode(FileSystemError):
    pass

class NotFound(FileSystemError):
    pass

class AlreadyExists(FileSystemError):
    pass

class NotADirectory(FileSystemError):
    pass

class IsADirectory(FileSystemError):
    pass

class DirectoryNotEmpty(FileSystemError):
    pass

class InvalidName(FileSystemError):
    pass


