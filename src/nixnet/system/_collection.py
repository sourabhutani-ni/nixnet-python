import typing  # NOQA: F401
from collections.abc import Iterable
from collections.abc import Sized

from nixnet import _cprops


class SystemCollection(Iterable, Sized):
    """Collection of System related objects."""

    def __init__(self, handle, prop_id, factory):
        # type: (int, int, typing.Any) -> None
        """Initialize a collection for a system object property."""
        self._handle = handle
        self._prop_id = prop_id
        self._factory = factory

    def __repr__(self):
        """Return a representation containing the collection type and handle."""
        return "{}(handle={})".format(type(self).__name__, self._handle)

    def __eq__(self, other):
        """Compare collections by their system handle and property identifier."""
        if isinstance(other, self.__class__):
            sys_other = typing.cast(SystemCollection, other)
            return self._handle == sys_other._handle and self._prop_id == sys_other._prop_id
        else:
            return NotImplemented

    def __ne__(self, other):
        """Return whether this collection differs from another collection."""
        result = self.__eq__(other)
        if result is NotImplemented:
            return result
        else:
            return not result

    def __hash__(self):
        """Return the hash of the system handle."""
        return hash(self._handle)

    def __len__(self):
        """Return the number of references in the collection."""
        return _cprops.get_session_ref_array_len(self._handle, self._prop_id)

    def __iter__(self):
        """Iterate over objects created from the collection's references."""
        for ref in _cprops.get_session_ref_array(self._handle, self._prop_id):
            yield self._factory(ref)
