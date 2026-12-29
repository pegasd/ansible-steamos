# Fastfetch

Run as the desktop user with facts gathered, Python 3 and HTTPS access to
the release archive. The role installs the binary in `~/bin/fastfetch`.
Add that directory to your shell path or call the executable directly.

Set the required `fastfetch_release` mapping with the archive URL (`url`),
version without a leading v (`version`) and archive path (`member`, e.g.
`fastfetch-linux-amd64/usr/bin/fastfetch`). Choose a build for the host CPU.

Set `fastfetch_config_source` to a controller JSONC file to manage
`~/.config/fastfetch/config.jsonc`. The default empty string preserves the
existing configuration. Check mode compares the binary version and the
optional configuration without downloading the archive or writing files.
