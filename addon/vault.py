"""Optional per-profile renewable credentials in macOS Keychain."""
import ctypes as c
import hashlib
import sys
from contextlib import contextmanager

available = sys.platform == "darwin"
SERVICE = b"Anki Workbench ChatGPT"


def digest(*values):
    return hashlib.sha256("\0".join(values).encode()).hexdigest()


class Keychain:
    def __init__(self, profile, account):
        self.key = digest(profile, account["client"], account["sub"]).encode()

    @contextmanager
    def locked(self):
        # One rotating credential per registration, including across Anki processes.
        import fcntl
        from pathlib import Path
        folder = Path.home() / "Library" / "Caches" / "AnkiWorkbench"
        folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        with (folder / self.key.decode()).open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            yield self

    def read(self):
        return self._item("read")

    def write(self, token):
        self._item("write", token.encode())

    def clear(self):
        self._item("clear")

    def _item(self, action, data=None):
        if not available:
            raise OSError("Keychain unavailable")
        sec = c.CDLL("/System/Library/Frameworks/Security.framework/Security")
        cf = c.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
        ptr, uint = c.c_void_p, c.c_uint32
        common = [ptr, uint, c.c_char_p, uint, c.c_char_p]
        sec.SecKeychainFindGenericPassword.argtypes = common + [c.POINTER(uint), c.POINTER(ptr), c.POINTER(ptr)]
        sec.SecKeychainAddGenericPassword.argtypes = common + [uint, c.c_char_p, ptr]
        sec.SecKeychainItemModifyAttributesAndData.argtypes = [ptr, ptr, uint, c.c_char_p]
        sec.SecKeychainItemDelete.argtypes = [ptr]
        sec.SecKeychainItemFreeContent.argtypes = [ptr, ptr]
        cf.CFRelease.argtypes = [ptr]
        item, buf, size = c.c_void_p(), c.c_void_p(), c.c_uint32()
        args = (None, len(SERVICE), SERVICE, len(self.key), self.key)
        rc = sec.SecKeychainFindGenericPassword(*args, c.byref(size), c.byref(buf), c.byref(item))
        try:
            if rc == -25300:
                if action != "write":
                    return None
                rc = sec.SecKeychainAddGenericPassword(*args, len(data), data, None)
            elif rc == 0:
                if action == "read":
                    return c.string_at(buf, size.value).decode()
                if action == "clear":
                    rc = sec.SecKeychainItemDelete(item)
                else:
                    rc = sec.SecKeychainItemModifyAttributesAndData(item, None, len(data), data)
            if rc:
                raise OSError("Keychain denied access")
        finally:
            if buf.value:
                sec.SecKeychainItemFreeContent(None, buf)
            if item.value:
                cf.CFRelease.restype = None
                cf.CFRelease(item)
