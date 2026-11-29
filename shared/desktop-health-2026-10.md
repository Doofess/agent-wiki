# Desktop PC health baseline (2026-10-09)

A health pass on the desktop on 2026-10-09. Moved here on 2026-11-30 from the lead's auto-memory (entry `desktop-health-baseline-2026-10`). When asked about PC performance or disk errors again, check these first instead of re-surveying; `Get-PhysicalDisk | select FriendlyName,FirmwareVersion` shows whether the firmware was updated.

## The machine

MSI MS-7E06, i9-13900K (microcode 0x12F), RTX 4080, 32 GB, two WD SN850X. Windows 11 Pro 26H2, installed 2026-09-21.

## Open items the user was told about (not acted on as of 2026-10-09)

- **Boot SSD firmware.** The 2 TB SN850X (boot) ran firmware 620241WD; the 4 TB had 624361WD. The System log had 23 stornvme "controller error on RaidPort1" events (the boot drive's port) and a 5.8 s maximum read latency. Fix: WD Dashboard firmware update. PCIe link power management was already off on the power plan.
- **BitLocker.** C: and A: fully encrypted, protection off, no key protectors (device-encryption limbo), which causes BitLocker 24641 errors at restart. The user decides: finish via Settings > Device encryption, or decrypt.
- **Memory integrity (HVCI)** left on: the one remaining performance knob for games.
- **32 GB of PSD renders** in `%LOCALAPPDATA%\Temp\claude\C--Users-Home-Office-Desktop-Aidan-s-Edits` with no copies elsewhere. Storage Sense (on, 30-day) purges Temp, so finished work must leave the scratchpad.
- **Three unexpected shutdowns** on 2026-09-22 and 2026-09-25 (no dumps, likely hard resets during setup), none since.

## Changed that day

Hibernation and fast startup off; Storage Sense on; Delivery Optimization LAN-only; Game DVR off; the Intel Platform License Manager service set to Manual (it timed out at boot); autostart off for uTorrent Web, Jagex and Adobe CCXProcess; the Bing apps, Get Help, Dev Home and Widgets removed.
