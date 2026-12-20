# Rex

Installs Rex under the desktop user's `~/.local/bin` using the official
installer. Run as the desktop user with gathered facts, a systemd user
manager, permission to enable lingering, and HTTPS access to the release
server. Rex's installer manages its service and socket units. The role
enables the socket so remote clients can start the server on demand.

`rex_install_channel` defaults to `stable` and selects the initial release
channel. An existing executable is retained. Check mode skips installation
and unit creation and checks the socket when both user units already exist.
