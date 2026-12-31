import ctypes  # type: ignore
import sys

from nixnet import errors


class PlatformUnsupportedError(errors.Error):
    """Raised when the current platform is not supported by nixnet."""

    def __init__(self, platform):
        """Initialize the error with the unsupported platform name."""
        message = "{0} is unsupported by this package.".format(platform)
        super(PlatformUnsupportedError, self).__init__(message, platform)


class XnetNotFoundError(errors.Error):
    """Raised when the NI-XNET native library cannot be loaded."""

    def __init__(self, *args):
        """Initialize the error for an unavailable NI-XNET installation."""
        message = (
            "Could not find an installation of NI-XNET. Please "
            "ensure that NI-XNET is installed on this machine or "
            "contact National Instruments for support."
        )
        super(XnetNotFoundError, self).__init__(message, *args)


class XnetFunctionNotSupportedError(errors.Error):
    """Raised when the NI-XNET library lacks a requested function."""

    def __init__(self, function):
        """Initialize the error with the unsupported function name."""
        message = (
            'The NI-XNET function "{0}" is not supported in this '
            "version of NI-XNET. Visit ni.com/downloads to upgrade your "
            "version of NI-XNET.".format(function)
        )
        super(XnetFunctionNotSupportedError, self).__init__(message, function)


class XnetLibrary(object):
    """Proxy Library to consolidate nixnet-specific logic."""

    def __init__(self, library):
        """Wrap a loaded NI-XNET library object."""
        self._library = library

    def __getattr__(self, function):
        """Return a native function or raise if it is unavailable."""
        try:
            return getattr(self._library, function)
        except AttributeError:
            raise XnetFunctionNotSupportedError(function)


def _import_win_lib():
    lib_name = "nixnet"
    try:
        cdll = ctypes.cdll.LoadLibrary(lib_name)
    except OSError:
        raise XnetNotFoundError()
    return XnetLibrary(cdll)


def _import_linux_lib():
    lib_name = "libnixnet.so"
    try:
        cdll = ctypes.cdll.LoadLibrary(lib_name)
    except OSError:
        raise XnetNotFoundError()
    return XnetLibrary(cdll)


def _import_unsupported():
    raise PlatformUnsupportedError(sys.platform)


if sys.platform.startswith("win") or sys.platform.startswith("cli"):
    import_lib = _import_win_lib
elif sys.platform.startswith("linux"):
    import_lib = _import_linux_lib
else:
    import_lib = _import_unsupported
