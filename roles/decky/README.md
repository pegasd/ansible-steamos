# decky

Installs Decky Loader, manages its system service, and installs selected plugin
and theme assets. Run the play as the SteamOS desktop account and provide
privilege escalation for system files. Use prebuilt plugin packages from trusted
sources, because Decky can run plugins as root.

| Variable | Default | Description |
| --- | --- | --- |
| `decky_release_url` | Required | URL of the Decky Loader executable for the target architecture. |
| `decky_version` | Required | Version written to the loader's version file. Change it with the URL when upgrading. |
| `decky_install_dir` | `/etc/decky-loader` | Loader installation directory. Defaults to `services/` under `decky_root` in stock mode. |
| `decky_stock_layout` | `false` | Preserve Decky's user-managed services directory and version marker and use the stock system unit. The executable remains root-owned. |
| `decky_release_checksum` | Empty | Optional checksum for the loader, in `sha256:...` format. |
| `decky_seed_plugins_only` | `false` | Install missing plugins only. Recognize directories named after the package or the plugin manifest name. |
| `decky_restart_on_change` | `true` | Set to false for a theme-only run if you reload CSS Loader separately. |
| `decky_root` | `~/homebrew` | Decky data root on the managed host. |
| `decky_loader_settings` | `branch: 0`, `store: 0`, `disabled_plugins: []` | Initial loader settings, written when `loader.json` is missing. |
| `decky_assets_source` | Required when managing assets | Directory on the controller with `plugins/`, `themes/`, or `settings/` subdirectories for the configured assets. |
| `decky_plugins` | `[]` | Plugin directories to copy from `plugins/`. |
| `decky_themes` | `[]` | CSS Loader theme or preset directories to copy from `themes/`. Include each desired preset dependency and its saved configuration. |
| `decky_settings` | `[]` | Entries with a relative `destination` under `settings/`. Set `force: false` on an entry to seed it only when missing. |

## CSS Loader presets

Set `decky_theme_preset` to a trusted CSS Loader preset manifest, including
its name and dependencies. Keep the preset folder and the folders of all
its components under `decky_assets_source/themes/`. The role stages these on
the controller and synchronizes them with checksums. This requires rsync
on both hosts and the ansible.posix collection. Do not list the same themes
under `decky_themes`.

- `decky_theme_options` merges component settings into the preset and the
  active configuration. Adding a key also includes that component.
- `decky_theme_files` maps relative file paths to their complete contents.
  Parent directories must already exist in the staged tree.
- `decky_absent_themes` lists retired directories to remove after a successful
  sync. It must not include the preset or a selected component.

The mappings default to empty and the retirement list defaults to empty.
With no preset the role skips all three options. To run just the preset tasks
on a provisioned system, select the `decky_themes` tag.

The role leaves unlisted plugin and theme entries in place. Keep credentials,
pairing data, and generated state outside the controller seed. Install any
plugin runtime dependencies separately.

Use Ansible to update the loader. Decky's in-app updater can replace the binary
and system unit. Restart Steam before expecting a new CEF debugging marker to
take effect. Check mode skips the loader download and systemd operations.

## Installing Straight to Play

Extract the [Straight to Play release ZIP](https://github.com/pegasd/decky-straight-to-play/releases)
under `plugins/` in the controller asset directory. Check that
`plugins/decky-straight-to-play/plugin.json` exists. Include the directory
in the desired plugin list, for example

```yaml
decky_plugins:
  - decky-straight-to-play
decky_seed_plugins_only: true
```

This seeds missing installations and preserves later updates installed
through Decky. Keep the release choice and other plugin names in the playbook.
