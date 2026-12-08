# ansible-steamos

Ansible collection `pegasd.steamos` for SteamOS. Run the roles as the target desktop user with facts gathered and a working user systemd instance. Keep host-specific versions, paths and secrets in the consuming playbook.

- `node_exporter` installs the release selected by `node_exporter_release` and manages a user service. Set `node_exporter_drm_enabled` to enable DRM collection. The default listen address is `:9100`.
- `steam_screenshots` configures uncompressed screenshot exports and syncs two directories with a user path unit. Specify `steam_screenshots_account_id`, `steam_screenshots_rclone_release`, `steam_screenshots_rclone_remote` and `steam_screenshots_rclone_directory`. The sync layout uses two sources under the user’s home directory and appends the systemd hostname specifier to the remote folder names. Steam must have already created the account's `localconfig.vdf`. Exit Steam before applying any change to the two settings.

Each release mapping requires `url`, `version` and `member`. The role downloads the release when the installed executable is missing or its reported version differs.

For a new installation, set `steam_screenshots_rclone_config_source` to a private controller-side file, optionally encrypted with Ansible Vault. The role seeds `~/.config/rclone/rclone.conf` once, enforces private file permissions and checks the named remote. rclone owns subsequent OAuth token updates. Replacing an existing remote or rotating credentials is a separate operation.

For local development, expose the checkout as `ansible_collections/pegasd/steamos` in a directory on `ANSIBLE_COLLECTIONS_PATH`. Existing hosts can be compared using `ansible-playbook --check --diff`. Check mode compares the installed binary versions and configuration files without downloading release artifacts or starting services.
