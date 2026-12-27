# wake_on_lan

Enables magic packet wake on a connected Ethernet adapter. Set
`wake_on_lan_interface` to the required Linux interface name. The role looks
up the active NetworkManager profile by UUID and replaces its wake triggers
with `magic`. It also updates the live device without cycling the link.

Only the two NetworkManager write tasks use privilege escalation. The driver
must expose a wake policy in sysfs and support magic packets.

Check mode reads the profile and kernel wake policy and reports pending
changes. Applying verifies the kernel wake policy. The role never suspends
the machine or changes firmware settings.
