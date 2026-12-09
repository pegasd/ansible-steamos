# node_exporter

Installs a Linux Node Exporter binary at `~/bin/node_exporter` and enables a
systemd user service. Run the role as the account that should own the service,
with Ansible facts gathered and a working user systemd instance.

| Variable | Default | Description |
| --- | --- | --- |
| `node_exporter_release` | Required | Release mapping with `url`, `version`, and `member`. Set `member` to the executable's path inside the ZIP or tar archive. |
| `node_exporter_web_listen_address` | `:9100` | Listen address passed to Node Exporter. |
| `node_exporter_drm_enabled` | `false` | Controls the user unit drop-in that adds `--collector.drm`. |

The installer downloads the release when the executable is missing or its
reported version differs. Changing the binary, unit, or drop-in restarts the
service on apply. Check mode previews file changes and skips service operations.
