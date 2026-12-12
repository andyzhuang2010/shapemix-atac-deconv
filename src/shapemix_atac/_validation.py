"""Hash peak names so their order can be checked later."""
import hashlib
from typing import Iterable

def ordered_feature_sha256(feature_names: Iterable[str]) -> str:
    """Hash the names in order, with each UTF-8 name's length stored first.

    The length takes 8 bytes. Without it, ["ab", "c"] and ["a", "bc"]
    would both turn into "abc" before hashing.
    """
    digest = hashlib.sha256()
    for feature_name in feature_names:
        if not isinstance(feature_name, str):
            raise TypeError("Feature names must be strings when computing feature_sha256.")
        encoded = feature_name.encode("utf-8")
        digest.update(len(encoded).to_bytes(8, byteorder="big", signed=False))
        digest.update(encoded)
    return digest.hexdigest()
