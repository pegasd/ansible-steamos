#!/usr/bin/python

DOCUMENTATION = r"""
---
module: release_binary
short_description: Install an executable from a release archive
version_added: "1.0.0"
description:
  - Downloads a ZIP or tar archive on the managed host, extracts the requested executable, and installs it at O(dest).
  - Skips the download when the existing executable reports the requested version and adjusts its mode if needed.
  - Reads the first line of standard output or standard error from C(--version). An optional C(v) prefix is accepted.
options:
  url:
    description: URL of the release archive.
    type: str
    required: true
  version:
    description: Expected version of the installed executable, without a leading C(v).
    type: str
    required: true
  member:
    description: Exact path of the executable inside the archive.
    type: str
    required: true
  dest:
    description: Destination path on the managed host. Its parent directory must exist.
    type: path
    required: true
  mode:
    description: Octal file mode for the executable. Quote it in YAML.
    type: str
    default: "0755"
attributes:
  check_mode:
    support: full
    description: Checks the installed version and permissions without downloading the archive or writing the executable.
  diff_mode:
    support: none
notes:
  - Use a trusted release URL. The module does not verify archive or binary checksums.
author:
  - pegasd (@pegasd)
"""

EXAMPLES = r"""
- name: Install Node Exporter for Linux amd64
  pegasd.steamos.release_binary:
    url: https://github.com/prometheus/node_exporter/releases/download/v1.13.1/node_exporter-1.13.1.linux-amd64.tar.gz
    version: '1.13.1'
    member: node_exporter-1.13.1.linux-amd64/node_exporter
    dest: "{{ ansible_facts.user_dir }}/bin/node_exporter"
    mode: '0755'
"""

RETURN = r"""
"""

import os
import re
import shutil
import stat
import subprocess
import tarfile
import tempfile
import zipfile

from ansible.module_utils.basic import AnsibleModule
from ansible.module_utils.urls import fetch_url


def has_version(path, version):
    try:
        result = subprocess.run(
            [path, "--version"], capture_output=True, timeout=10, check=False
        )
    except (OSError, subprocess.TimeoutExpired):
        return False

    pattern = rb"(?:^|\s)v?" + re.escape(version.encode("ascii")) + rb"(?=\s|$)"
    first_lines = result.stdout.splitlines()[:1] + result.stderr.splitlines()[:1]
    return result.returncode == 0 and any(re.search(pattern, line) for line in first_lines)


def main():
    module = AnsibleModule(
        argument_spec=dict(
            url=dict(type="str", required=True),
            version=dict(type="str", required=True),
            member=dict(type="str", required=True),
            dest=dict(type="path", required=True),
            mode=dict(type="str", default="0755"),
        ),
        supports_check_mode=True,
    )
    args = module.params
    dest = args["dest"]
    try:
        current = os.lstat(dest) if os.path.lexists(dest) else None
        if current and not stat.S_ISREG(current.st_mode):
            module.fail_json(msg="Destination must be a regular file")
        same_version = current is not None and has_version(dest, args["version"])
        mode = int(args["mode"], 8)
        changed = not same_version or stat.S_IMODE(current.st_mode) != mode

        if changed and not module.check_mode:
            if not same_version:
                with tempfile.TemporaryDirectory(dir=module.tmpdir) as directory:
                    archive = os.path.join(directory, "archive")
                    binary = os.path.join(directory, "binary")
                    response, info = fetch_url(module, args["url"])
                    if response is None or info["status"] != 200:
                        module.fail_json(msg="Release download failed", status=info["status"])
                    with response, open(archive, "wb") as target:
                        shutil.copyfileobj(response, target)

                    with open(binary, "wb") as target:
                        if zipfile.is_zipfile(archive):
                            with zipfile.ZipFile(archive) as release, release.open(args["member"]) as source:
                                shutil.copyfileobj(source, target)
                        else:
                            with tarfile.open(archive, "r:*") as release:
                                member = release.getmember(args["member"])
                                if not member.isfile():
                                    module.fail_json(msg="Release member must be a regular file")
                                with release.extractfile(member) as source:
                                    shutil.copyfileobj(source, target)
                    os.chmod(binary, mode)
                    module.atomic_move(binary, dest)
            os.chmod(dest, mode)
        module.exit_json(changed=changed)
    except (OSError, ValueError, KeyError, tarfile.TarError, zipfile.BadZipFile) as error:
        module.fail_json(msg=str(error))


if __name__ == "__main__":
    main()
