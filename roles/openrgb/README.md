# openrgb

Installs an OpenRGB AppImage and a shared script for static lighting. A systemd
user unit runs the script at login. A system unit runs it as the desktop user
after resume. Installing the system unit requires privilege escalation. The
desktop user needs access to the RGB devices. Install any required OpenRGB udev
rules separately.

| Variable | Default | Description |
| --- | --- | --- |
| `openrgb_appimage_source` | Required | Path to the AppImage on the Ansible controller. |
| `openrgb_devices` | Required | List of OpenRGB device selectors to apply. |
| `openrgb_color` | Required | Static RGB color as a six-digit hexadecimal string without a leading hash. |
| `openrgb_resume_delay` | `2` | Seconds to wait after resume before applying lighting. |

Check mode previews the script, AppImage, and unit changes. Unit enablement and
the handler that applies lighting run only on apply.
