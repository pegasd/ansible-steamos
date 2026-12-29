# ansible-steamos

Ansible collection `pegasd.steamos` for SteamOS. Run the roles as the target
desktop user with facts gathered and a working systemd user instance. Roles
that manage system units require privilege escalation. Keep host-specific
versions, paths, and secrets in the consuming playbook.

## Roles

- [fastfetch](roles/fastfetch/README.md) installs Fastfetch and an optional user configuration.

- [rex](roles/rex/README.md) installs a socket-activated personal Rex server.
- [local_llm](roles/local_llm/README.md) runs Ollama and optional Open WebUI as user services.

- [node_exporter](roles/node_exporter/README.md) installs a Prometheus exporter with optional DRM metrics.
- [wake_on_lan](roles/wake_on_lan/README.md) enables magic packet wake on an active Ethernet connection.
- [steam_screenshots](roles/steam_screenshots/README.md) configures Steam screenshot exports and syncs them with rclone.
- [jonsbo_th](roles/jonsbo_th/README.md) drives a Jonsbo TH temperature display.
- [openrgb](roles/openrgb/README.md) applies static RGB lighting at login and after resume.
- [decky](roles/decky/README.md) manages Decky Loader and selected plugins, themes, and settings.

## Development

Expose the checkout as `ansible_collections/pegasd/steamos` in a directory on
`ANSIBLE_COLLECTIONS_PATH`. Preview changes on an existing host with
`ansible-playbook --check --diff`. Check mode skips artifact downloads and
service operations.
