# local_llm

Installs upstream Ollama in the SteamOS desktop user's home and enables
`ollama.service` in the user's systemd manager. Ollama can load multiple
models on demand. Optional Open WebUI provides a browser dashboard and chat
interface through a separate `open-webui.service`.

Run as the desktop user with facts gathered and an active systemd user
manager. The role targets x86-64 SteamOS and requires GNU tar, zstd, internet
access and disk space for the releases, model weights and optional WebUI
dependencies. Vulkan uses the host GPU driver. User services start with the
user manager and can run before login if lingering is already enabled.

| Variable | Default | Purpose |
| --- | --- | --- |
| `local_llm_ollama_version` | Required | Ollama release version without the leading v |
| `local_llm_ollama_checksum` | Required | Published archive digest with algorithm prefix |
| `local_llm_models` | `[]` | Exact Ollama model tags to pull if missing |
| `local_llm_context_length` | `32768` | Default token context |
| `local_llm_vulkan` | `true` | Enable the Vulkan backend |
| `local_llm_dashboard_enabled` | `false` | Enable Open WebUI |
| `local_llm_dashboard_port` | `8080` | Open WebUI loopback port |
| `local_llm_uv_version` | Required for dashboard | uv release version |
| `local_llm_uv_checksum` | Required for dashboard | Published uv archive digest with algorithm prefix |
| `local_llm_webui_version` | Required for dashboard | Open WebUI package version |

Both services bind to loopback. Forward port 11434 and the configured dashboard port over SSH for
remote access. Open WebUI prompts for its initial administrator account.
It installs Python and its package dependencies through uv on first start
and stores application state under the user's systemd state directory.
Model files stay in Ollama's data directory. Removing a tag from the role's
list leaves the downloaded model in place.

Check mode previews unit templates where their parent directories exist.
It skips archive downloads, service operations and model pulls.
