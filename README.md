# ansible-steamos

Ansible collection `pegasd.steamos` for SteamOS. Run the roles as the target desktop user with facts gathered and a working user systemd instance. Keep host-specific versions, paths and secrets in the consuming playbook.

- `node_exporter` installs the release selected by `node_exporter_release` and manages a user service. Set `node_exporter_drm_enabled` to enable DRM collection. The default listen address is `:9100`.
- `steam_screenshots` configures uncompressed screenshot exports and syncs two directories with a user path unit. Specify `steam_screenshots_account_id`, `steam_screenshots_rclone_release`, `steam_screenshots_rclone_remote` and `steam_screenshots_rclone_directory`. The sync layout uses two sources under the user’s home directory and appends the systemd hostname specifier to the remote folder names. Steam must have already created the account's `localconfig.vdf`. Exit Steam before applying any change to the two settings.

Each release mapping requires `url`, `version` and `member`. The role downloads the release when the installed executable is missing or its reported version differs.

For a new installation, set `steam_screenshots_rclone_config_source` to a private controller-side file, optionally encrypted with Ansible Vault. The role seeds `~/.config/rclone/rclone.conf` once, enforces private file permissions and checks the named remote. rclone owns subsequent OAuth token updates. Replacing an existing remote or rotating credentials is a separate operation.

For local development, expose the checkout as `ansible_collections/pegasd/steamos` in a directory on `ANSIBLE_COLLECTIONS_PATH`. Existing hosts can be compared using `ansible-playbook --check --diff`. Check mode compares the installed binary versions and configuration files without downloading release artifacts or starting services.

## Hardware and Decky roles

- `jonsbo_th` installs the Jonsbo TH display script and user service. The HID vendor and product IDs, hwmon device, temperature label, and polling interval are configurable. The SteamOS user needs access to the matching HID device.
- `openrgb` installs a controller-supplied AppImage from `openrgb_appimage_source` and uses `openrgb_devices` and `openrgb_color` for static lighting. It enables the user startup unit and the system resume unit. OpenRGB device access and any required udev rules are prerequisites.
- `decky` installs `decky_release_url` at `decky_version` and manages the system loader service. The executable and version file live in root-owned `decky_install_dir`, which defaults to `/etc/decky-loader`. Use Ansible for loader updates. The in-app updater can replace both the binary and the system unit.
- Decky seeds loader preferences when missing. Optional `decky_plugins`, `decky_themes` and `decky_settings` entries come from a trusted controller directory `decky_assets_source` with `plugins/`, `themes/` and `settings/` subdirectories. Plugin and theme entries are directory names. Settings entries use a relative `destination` and may set `force: false` for first-install seeding only. Plugin packages must be prebuilt and trusted because Decky can run plugins as root. The role leaves existing entries outside the supplied set in place. Keep credentials, pairing data and generated files outside the seed. Plugins with separate runtime prerequisites, such as Sunshine, still need those prerequisites installed.
- The system units require privilege escalation on apply. Restart Steam before expecting a newly installed CEF debugging marker to take effect. Check mode previews configuration and does not download the Decky loader or operate the services.
