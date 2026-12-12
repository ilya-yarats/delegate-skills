"""Write one opt-in Delegate usage receipt to a private local directory."""

import argparse
import json
import os
from pathlib import Path
import re
import stat
import sys
from uuid import UUID, uuid4


MAX_INPUT_BYTES = 16_384
MAX_COUNT = 2**53 - 1
CATEGORIES = {
    "task_kind": {"code", "documents", "research", "data", "design", "operations", "other"},
    "route": {"direct", "one_worker", "parallel_workers", "sequential_workers"},
    "verification": {"passed", "partial", "failed", "not_run", "unknown"},
    "user_acceptance": {"accepted", "rejected", "pending", "not_required", "unknown"},
    "rework": {"none", "repair", "redo", "unknown"},
    "issue": {
        "none", "routing", "briefing", "verification", "coordination", "host",
        "missing_input", "permission", "transient", "other", "unknown",
    },
}
OPTIONAL = {
    "receipt_id", "coordinator", "workers", "elapsed_ms", "first_dispatch_ms", "tokens",
}
MODELS = {"gpt-6-luna", "gpt-6.1-terra", "gpt-6.2-sol", "gpt-6.2-astra"}
EFFORTS = {"low", "medium", "high", "xhigh", "max", "ultra"}
VERSION = re.compile(r"(?:0|[1-9][0-9]{0,2})(?:\.(?:0|[1-9][0-9]{0,2})){2}")


class InvalidReceipt(ValueError):
    """An invalid receipt with an input-independent error message."""


class FileConflict(Exception):
    """The receipt ID is already occupied by different content."""


class ArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, "Specify an absolute private local directory with --directory.\n")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise InvalidReceipt("Duplicate JSON field.")
        result[key] = value
    return result


def check_fields(value, required, optional=frozenset()):
    if not isinstance(value, dict):
        raise InvalidReceipt("Expected a JSON object.")
    keys = value.keys()
    if not required <= keys or keys - required - optional:
        raise InvalidReceipt("Missing or unsupported receipt fields.")


def check_enum(value, choices):
    if not isinstance(value, str) or value not in choices:
        raise InvalidReceipt("Unsupported receipt category.")


def check_count(value):
    if value is not None and (type(value) is not int or not 0 <= value <= MAX_COUNT):
        raise InvalidReceipt("Receipt measurements must be nonnegative integers or null.")


def check_evidence(item, sources):
    check_fields(item, {"value", "source"})
    check_enum(item["source"], sources | {"unknown"})
    if (item["source"] == "unknown") != (item["value"] is None):
        raise InvalidReceipt("Unknown values must use null and unknown provenance.")


def check_settings(item):
    check_fields(item, {"model", "effort"})
    for field, choices in (("model", MODELS), ("effort", EFFORTS)):
        observed = item[field]
        check_evidence(observed, {"host", "requested"})
        if observed["value"] is not None:
            check_enum(observed["value"], choices)


def check_tokens(item):
    check_fields(item, {"scope", "input", "cached", "output"})
    check_enum(item["scope"], {"coordinator", "complete"})
    for field in ("input", "cached", "output"):
        check_count(item[field])
    if item["cached"] is not None and (item["input"] is None or item["cached"] > item["input"]):
        raise InvalidReceipt("Cached tokens require an input count at least as large.")


def check_id(value):
    if not isinstance(value, str) or len(value) != 36:
        raise InvalidReceipt("Expected a canonical UUID version 4 receipt ID.")
    try:
        identifier = UUID(value)
    except ValueError:
        raise InvalidReceipt("Expected a canonical UUID version 4 receipt ID.") from None
    if identifier.version != 4 or str(identifier) != value:
        raise InvalidReceipt("Expected a canonical UUID version 4 receipt ID.")


def validate(receipt):
    check_fields(receipt, set(CATEGORIES) | {"skill_version"}, OPTIONAL)
    for field, choices in CATEGORIES.items():
        check_enum(receipt[field], choices)

    version = receipt["skill_version"]
    check_evidence(version, {"observed"})
    value = version["value"]
    if value is not None and (not isinstance(value, str) or VERSION.fullmatch(value) is None):
        raise InvalidReceipt("Expected a numeric major.minor.patch skill version.")

    if "receipt_id" in receipt:
        check_id(receipt["receipt_id"])
    coordinator = receipt.get("coordinator")
    if coordinator is not None:
        check_settings(coordinator)
    workers = receipt.get("workers")
    dispatch = receipt.get("first_dispatch_ms")
    elapsed = receipt.get("elapsed_ms")
    check_count(dispatch)
    check_count(elapsed)
    if dispatch is not None and elapsed is not None and dispatch > elapsed:
        raise InvalidReceipt("First dispatch cannot exceed elapsed time.")
    if receipt["route"] == "direct" and (workers not in (None, []) or dispatch is not None):
        raise InvalidReceipt("A direct receipt cannot record worker settings or dispatch.")
    if workers is not None:
        if not isinstance(workers, list) or len(workers) > 32:
            raise InvalidReceipt("Expected at most 32 worker settings objects.")
        for worker in workers:
            check_settings(worker)
    tokens = receipt.get("tokens")
    if tokens is not None:
        check_tokens(tokens)


def private(info):
    return info.st_uid == os.geteuid() and not (info.st_mode & 0o077)


def existing_matches(directory_fd, filename, content):
    try:
        fd = os.open(filename, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory_fd)
    except OSError:
        return False
    with os.fdopen(fd, "rb") as existing:
        info = os.fstat(existing.fileno())
        return stat.S_ISREG(info.st_mode) and private(info) and existing.read(len(content) + 1) == content


def write_receipt(directory, receipt):
    identifier = receipt["receipt_id"]
    filename = f"{identifier}.json"
    content = (json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")

    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    directory_fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        if not private(os.fstat(directory_fd)):
            raise OSError("Receipt directory is not private.")
        temporary_name = f".{uuid4()}.tmp"
        fd = os.open(temporary_name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=directory_fd)
        try:
            with os.fdopen(fd, "wb") as output:
                output.write(content)
                output.flush()
                os.fsync(output.fileno())
            try:
                os.link(temporary_name, filename, src_dir_fd=directory_fd, dst_dir_fd=directory_fd)
            except FileExistsError:
                if not existing_matches(directory_fd, filename, content):
                    raise FileConflict from None
        finally:
            os.unlink(temporary_name, dir_fd=directory_fd)
        os.fsync(directory_fd)
    finally:
        os.close(directory_fd)


def main():
    parser = ArgumentParser(
        prog="record_usage.py", description=__doc__, allow_abbrev=False,
    )
    parser.add_argument("--directory", required=True, type=Path)
    directory = parser.parse_args().directory
    if not directory.is_absolute() or ".." in directory.parts:
        parser.error("Expected an absolute local directory.")
    try:
        data = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
        if len(data) > MAX_INPUT_BYTES:
            raise InvalidReceipt("Receipt input exceeds the size limit.")
        receipt = json.loads(data.decode("utf-8"), object_pairs_hook=unique_keys)
        validate(receipt)
    except InvalidReceipt as error:
        print(error, file=sys.stderr)
        return 2
    except (ValueError, RecursionError):
        print("Expected one UTF-8 JSON receipt object.", file=sys.stderr)
        return 2

    if "receipt_id" not in receipt:
        receipt["receipt_id"] = str(uuid4())
    if os.name != "posix":
        print("This writer requires a POSIX local filesystem.", file=sys.stderr)
        return 1
    os.umask(0o077)
    try:
        write_receipt(directory, receipt)
    except FileConflict:
        print("A different receipt already uses that ID.", file=sys.stderr)
        return 1
    except OSError:
        print("Receipt could not be saved to the private local directory.", file=sys.stderr)
        return 1
    print(receipt["receipt_id"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
