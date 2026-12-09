#!/usr/bin/python

DOCUMENTATION = r"""
---
module: steam_screenshot_settings
short_description: Configure Steam's uncompressed screenshot export
version_added: "1.0.0"
description:
  - Enables uncompressed screenshot exports and sets their destination in an existing Steam account VDF file.
  - Updates the two screenshot keys in the C(UserLocalConfigStore/System) section and preserves unrelated settings.
  - Refuses to write changes while Steam is running as the same user.
options:
  path:
    description: Path to the existing C(localconfig.vdf) for the Steam account on the managed host.
    type: path
    required: true
  directory:
    description: Destination directory to record in Steam. Create it separately if needed.
    type: path
    required: true
attributes:
  check_mode:
    support: full
    description: Reports whether the settings would change without writing the VDF file.
  diff_mode:
    support: none
notes:
  - Run as the Steam account's desktop user on Linux. The module uses C(/proc) to check whether Steam is running.
  - The VDF file must already contain a C(UserLocalConfigStore/System) section.
author:
  - pegasd (@pegasd)
"""

EXAMPLES = r"""
- name: Enable uncompressed screenshots for a Steam account
  pegasd.steamos.steam_screenshot_settings:
    path: "{{ ansible_facts.user_dir }}/.local/share/Steam/userdata/{{ steam_account_id }}/config/localconfig.vdf"
    directory: "{{ ansible_facts.user_dir }}/.screenshots"
"""

RETURN = r"""
"""

import os
import re
import tempfile
from pathlib import Path

from ansible.module_utils.basic import AnsibleModule


TOKEN = re.compile(rb'//[^\r\n]*|"((?:\\.|[^"\\])*)"|[{}]|[^\s"{}]+')
SECTION = (b"userlocalconfigstore", b"system")


def update_settings(data, directory):
    values = {
        b"ingameoverlayscreenshotsaveuncompressed": (
            b"InGameOverlayScreenshotSaveUncompressed", b"1"
        ),
        b"ingameoverlayscreenshotsaveuncompressedpath": (
            b"InGameOverlayScreenshotSaveUncompressedPath", directory
        ),
    }
    tokens = [match for match in TOKEN.finditer(data) if not match[0].startswith(b"//")]
    path = []
    matches = set()
    edits = []
    closing = None
    index = 0
    while index < len(tokens):
        key = tokens[index]
        if key[0] == b"}":
            if tuple(path) == SECTION:
                if closing is not None:
                    raise ValueError("Duplicate Steam System section")
                closing = key.start()
            if not path:
                raise ValueError("Unbalanced Steam configuration")
            path.pop()
            index += 1
            continue
        if key[0] == b"{" or index + 1 == len(tokens):
            raise ValueError("Unexpected token in Steam configuration")
        value = tokens[index + 1]
        name = (key[1] or key[0]).lower()
        if value[0] == b"{":
            path.append(name)
        elif value[0] == b"}":
            raise ValueError("Missing Steam configuration value")
        elif tuple(path) == SECTION and name in values:
            if name in matches:
                raise ValueError("Duplicate Steam screenshot setting")
            matches.add(name)
            replacement = b'"' + values[name][1] + b'"'
            if value[0] != replacement:
                edits.append((value.start(), value.end(), replacement))
        index += 2
    if path or closing is None:
        raise ValueError("Could not locate a balanced UserLocalConfigStore/System section")

    missing = [pair for name, pair in values.items() if name not in matches]
    if missing:
        start = data.rfind(b"\n", 0, closing) + 1
        if data[start:closing].strip():
            start = closing
        newline = b"\r\n" if b"\r\n" in data else b"\n"
        lines = [b'\t\t"' + key + b'"\t\t"' + value + b'"' + newline for key, value in missing]
        prefix = newline if start == closing else b""
        edits.append((start, start, prefix + b"".join(lines)))

    for start, end, replacement in reversed(edits):
        data = data[:start] + replacement + data[end:]
    return data


def steam_running():
    for process in Path("/proc").iterdir():
        if process.name.isdecimal():
            try:
                if process.stat().st_uid == os.getuid() and (process / "comm").read_bytes().strip() == b"steam":
                    return True
            except (FileNotFoundError, ProcessLookupError, PermissionError):
                continue
    return False


def main():
    module = AnsibleModule(
        argument_spec=dict(path=dict(type="path", required=True), directory=dict(type="path", required=True)),
        supports_check_mode=True,
    )
    path = Path(module.params["path"])
    directory = os.fsencode(module.params["directory"])
    if any(char in directory for char in (b'"', b"\\", b"\r", b"\n")):
        module.fail_json(msg="Unsupported character in Steam screenshot directory")
    try:
        if path.is_symlink() or not path.is_file():
            module.fail_json(msg="Expected an existing Steam account localconfig.vdf")
        original = path.read_bytes()
        updated = update_settings(original, directory)
        changed = original != updated
        if changed and not module.check_mode:
            if steam_running():
                module.fail_json(msg="Exit Steam before applying screenshot settings to avoid an overwrite")
            with tempfile.TemporaryDirectory(dir=module.tmpdir) as temporary:
                candidate = Path(temporary) / "localconfig.vdf"
                candidate.write_bytes(updated)
                if path.read_bytes() != original:
                    module.fail_json(msg="Steam configuration changed during the update")
                module.atomic_move(str(candidate), str(path))
        module.exit_json(changed=changed)
    except (OSError, ValueError) as error:
        module.fail_json(msg=str(error))


if __name__ == "__main__":
    main()
