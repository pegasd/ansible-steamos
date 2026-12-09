# steam_screenshots

Enables Steam's uncompressed screenshot export and installs a systemd user
watcher that copies both Steam and desktop screenshots with rclone. Steam must
have created the account's `localconfig.vdf`. Exit Steam before applying any
change to its screenshot settings.

| Variable | Default | Description |
| --- | --- | --- |
| `steam_screenshots_account_id` | Required | Directory name under Steam's `userdata/`. |
| `steam_screenshots_rclone_release` | Required | Release mapping with `url`, `version`, and the path `member` of the executable inside the ZIP or tar archive. |
| `steam_screenshots_rclone_remote` | Required | Name of the rclone remote, without a trailing colon. |
| `steam_screenshots_rclone_directory` | Required | Base destination directory on the remote. |
| `steam_screenshots_export_dir` | `.screenshots` | Steam export directory relative to the user's home. |
| `steam_screenshots_desktop_dir` | `Pictures/Screenshots` | Desktop screenshot directory relative to the user's home. |
| `steam_screenshots_rclone_config_source` | Empty | Private controller-side configuration file used to seed a missing config. An Ansible Vault encrypted file is supported. |
| `steam_screenshots_rclone_config_dir_mode` | `0700` | Mode of `~/.config/rclone`. |

The watcher uses `rclone copy` with destinations named
`<hostname>_gamemode` and `<hostname>_desktopmode` beneath the base directory.
Existing `rclone.conf` content is preserved so rclone can refresh OAuth tokens.
The role enforces mode `0600` on the file and checks that the named remote
exists on apply. Check mode skips the remote check and watcher activation.
