# jonsbo_th

Installs a Python 3 script and systemd user service for the Jonsbo TH temperature
display. The script reads temperature from Linux hwmon and discovers the matching
HID device at runtime. The service user needs read access to the sensor and
write access to the HID device.

| Variable | Default | Description |
| --- | --- | --- |
| `jonsbo_th_vendor_id` | `'5131'` | Four-digit USB HID vendor ID in hexadecimal. |
| `jonsbo_th_product_id` | `'2007'` | Four-digit USB HID product ID in hexadecimal. |
| `jonsbo_th_hwmon_name` | `k10temp` | Linux hwmon sensor name. |
| `jonsbo_th_temperature_label` | `Tctl` | Temperature channel label. |
| `jonsbo_th_interval` | `0.5` | Update interval in seconds. |

Changes to the script or unit restart the service on apply. Check mode previews
those files without accessing the hardware or operating the service.
