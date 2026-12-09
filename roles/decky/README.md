# decky

Installs Decky Loader, manages its system service, and installs selected plugin
and theme assets. Run the play as the SteamOS desktop account and provide
privilege escalation for system files. Use prebuilt plugin packages from trusted
sources, because Decky can run plugins as root.

| Variable | Default | Description |
| --- | --- | --- |
| `decky_release_url` | Required | URL of the Decky Loader executable for the target architecture. |
| `decky_version` | Required | Version written to the loader's version file. Change it with the URL when upgrading. |
| `decky_install_dir` | `/etc/decky-loader` | Root-owned loader installation directory. |
| `decky_root` | `~/homebrew` | Decky data root on the managed host. |
| `decky_loader_settings` | `branch: 0`, `store: 0`, `disabled_plugins: []` | Initial loader settings, written when `loader.json` is missing. |
| `decky_assets_source` | Required when managing assets | Directory on the controller with `plugins/`, `themes/`, or `settings/` subdirectories for the configured assets. |
| `decky_plugins` | `[]` | Plugin directories to copy from `plugins/`. |
| `decky_themes` | `[]` | CSS Loader theme or preset directories to copy from `themes/`. Include each desired preset dependency and its saved configuration. |
| `decky_settings` | `[]` | Entries with a relative `destination` under `settings/`. Set `force: false` on an entry to seed it only when missing. |

The role leaves unlisted plugin and theme entries in place. Keep credentials,
pairing data, and generated state outside the controller seed. Install any
plugin runtime dependencies separately.

Use Ansible to update the loader. Decky's in-app updater can replace the binary
and system unit. Restart Steam before expecting a new CEF debugging marker to
take effect. Check mode skips the loader download and systemd operations.
