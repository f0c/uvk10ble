# BLE Asst for UV-K10 Pro — App Store Release & Submission Guide

This document contains the complete **Apple App Store Connect** metadata, compliance declarations, privacy nutrition labels, review notes, hardware verification checklist, and Xcode Archive/TestFlight submission workflow for **BLE Asst for UV-K10 Pro** (home screen name `UVK10 BLE`, `com.haow.uvk10ble`).

---

## 1. Build & Signing Configuration

| Field | Value |
|---|---|
| **Display Name (`CFBundleDisplayName`)** | `UVK10 BLE` |
| **Bundle Name (`CFBundleName`)** | `UVK10 BLE` |
| **Bundle Identifier** | `com.haow.uvk10ble` |
| **Version (`MARKETING_VERSION`)** | `1.1` |
| **Build (`CURRENT_PROJECT_VERSION`)** | `4` *(increment for every App Store Connect upload)* |
| **Development Team** | `SPL832P6J9` |
| **Deployment Target** | `iOS 16.0` (iPhone, Portrait) |
| **Primary Language** | English (U.S.) |
| **Supported Localizations** | `en`, `zh-Hans`, `zh-Hant`, `ja`, `fr`, `es` |
| **Background Modes** | `bluetooth-central` (`Uses Bluetooth LE accessories`) |
| **Category** | Primary: `Utilities` / Secondary: `Navigation` |

---

## 2. App Store Connect Metadata (Character-Limit Compliant)

### 2.1 English (U.S.) — Primary Storefront

- **App Name** *(max 30 chars)*:
  `BLE Asst for UV-K10 Pro`
- **Subtitle** *(max 30 chars)*:
  `BLE Radio, APRS & Satellite`
- **Promotional Text** *(max 170 chars — editable without new build)*:
  `Wirelessly program channels, sync phone GPS & time, monitor VFO A/B status, track APRS stations, and predict amateur satellite passes for your UV-K10 Pro.`
- **Keywords** *(max 100 chars, comma-separated, no spaces after commas)*:
  `ham radio,aprs,amateur radio,ble,transceiver,satellite,doppler,vhf,uhf,walkie talkie,k10,programming`
- **Description** *(max 4,000 chars)*:
  > **BLE Asst for UV-K10 Pro** (UVK10 BLE on the Home Screen) is a native iOS Bluetooth Low Energy (BLE) companion app designed for the Quansheng UV-K10 Pro handheld amateur radio transceiver (stock firmware v8.02.16).
  >
  > **Live Radio Dashboard**
  > • View real-time VFO A/B frequency, channel mode, and dual-watch status over BLE.
  > • Sync your iPhone's clock and GPS position directly to the radio's Bluetooth GPS memory with one tap—no reboot required and without overwriting your stored Fixed Position.
  >
  > **Wireless Channel & Settings Programming**
  > • Read, edit, and write up to 1,024 memory channels wirelessly, including RX frequency, offset, TX power, bandwidth, modulation (FM/AM/SSB/CW), step, CTCSS tones, and channel names.
  > • Configure General, Work, Accessories, and complete Menu 9 APRS settings with offline JSON backup and import.
  > • Automatically updates channel band attributes and reboots the radio cleanly after writes.
  >
  > **APRS Map, Monitor & Messaging**
  > • Track nearby APRS stations on native Apple Maps with standard APRS symbol tables, local APRS-IS caching, and configurable age filters (15 min to 24 hr).
  > • Monitor live AX.25 packets, send position beacons, and exchange APRS messages over BLE.
  >
  > **Amateur Satellite Tracking & Doppler**
  > • Predict 18-hour amateur satellite passes using an onboard orbit model (Kepler elements with J2 secular perturbations, from CelesTrak TLEs) and preview full horizon-to-horizon ground tracks.
  > • Generate and write 5-step Doppler memory channels (CH-991 to CH-995) for all supported satellites, including ISS SSTV.
  >
  > **Read-Only Hardware Backup & Safety**
  > • Safely back up the 4 KB factory calibration sector (with SHA-256 checksum) and full 2 MB external flash memory.
  > • Built-in write protection blocks writes to calibration, Si4732 patch, device info, and OTA regions.
  >
  > **Note:** Wireless radio programming and RF APRS require a Quansheng UV-K10 Pro transceiver with Bluetooth enabled. APRS-IS map monitoring, satellite pass prediction, and offline channel/settings editing work without hardware connected.
- **What's New in Version 1.1**:
  > • Settings are fully translated in all six languages, including side-key actions and option names.
  > • Channel names, the welcome text and APRS comments in Chinese or Japanese are now written safely: they are cut to fit their field instead of spilling into the next one.
  > • "Write all channels" writes each channel to its own slot, also when the list has gaps (for example CH-1 and CH-50 only).
  > • CSV import keeps SSB and CW channels.
  > • More reliable Bluetooth: every frame from the radio is checked, packets are handled in order, and a transfer stops right away when the radio disconnects or you cancel.
  > • The app only writes channels, channel bands, settings and APRS settings; every other memory area of the radio is protected.
  > • Turning iGate off no longer clears the APRS map.
  > • Satellite data updates report an error when the server does not answer correctly.
  > • Removed three settings that had no effect; map pins follow light and dark mode.
  > • New name on the Home Screen: UVK10 BLE.

- **What's New in Version 1.0.0**:
  > Initial release of UV-K10 Pro for stock firmware v8.02.16:
  > • Live BLE dashboard with VFO A/B status and one-tap Time & BT Location sync.
  > • Full 1,024-channel and system/APRS settings programming with offline backup/import.
  > • Native APRS map with APRS-IS caching, packet monitor, and messaging.
  > • 18-hour amateur satellite pass prediction with 5-step Doppler channel programming.
  > • Read-only 4 KB calibration and 2 MB full flash backup.

### 2.2 简体中文 (`zh-Hans`) — Localized Storefront

- **App 名称** *(≤ 30 字符)*:
  `BLE Asst for UV-K10 Pro`
- **副标题** *(≤ 30 字符)*:
  `蓝牙写频、APRS 与卫星追踪`
- **宣传文本** *(≤ 170 字符)*:
  `通过蓝牙无线读写频道与完整设置，实时查看双段状态，一键同步时间与蓝牙定位，并集成 APRS 地图与业余卫星多普勒预报。`
- **关键词** *(≤ 100 字符)*:
  `业余无线电,对讲机,写频,APRS,卫星,多普勒,蓝牙,UVK10,泉盛,电台,手台,定位`
- **版本 1.1 新内容**:
  > • 设置页 6 种语言全部翻译，包括侧键功能和各项选项名称。
  > • 中文、日文的信道名、开机标语和 APRS 注释写入更安全：超长时按字段截断，不会挤占相邻数据。
  > • 「批量写入信道」在信道不连续时（例如只有 CH-1 和 CH-50）也会写到各自的位置。
  > • 导入 CSV 时保留 SSB 和 CW 信道。
  > • 蓝牙更可靠：校验电台发来的每一帧，按顺序处理数据包，电台断开或手动取消时立即停止传输。
  > • App 只写信道、信道频段、设置和 APRS 设置，电台其他存储区域一律受保护。
  > • 关闭 iGate 不再清空 APRS 地图。
  > • 卫星轨道数据更新失败时会如实提示。
  > • 删除了三个不起作用的设置项；地图图标随浅色、深色模式切换。
  > • 主屏幕名称改为 UVK10 BLE。
- **描述**:
  > **BLE Asst for UV-K10 Pro**（主屏幕名称 UVK10 BLE）是专为泉盛 UV-K10 Pro 业余无线电手台（原厂固件 v8.02.16）打造的原生 iOS 低功耗蓝牙（BLE）伴侣应用。
  >
  > **实时电台面板**
  > • 实时查看 A/B 双频频率、VFO/频道模式与双守候状态。
  > • 一键通过蓝牙同步手机时间与实时 GPS 定位，即时生效、无需重启，且不改写电台固定坐标。
  >
  > **无线写频与完整设置**
  > • 无线读取、编辑与写入多达 1024 个记忆信道，支持频率、差频、功率、带宽、调制（FM/AM/SSB/CW）、步进、CTCSS 亚音与信道名称，并支持离线备份与导入。
  > • 可视化配置基本设置、工作模式、配件信息与 Menu 9 完整 APRS 参数，写入后自动更新频段属性并重启生效。
  >
  > **APRS 地图、监听与消息**
  > • 基于原生地图渲染标准 APRS 图标，支持 APRS-IS 本地缓存、时间窗口过滤与实时数据包监听及消息收发。
  >
  > **业余卫星预报与多普勒写频**
  > • 内置轨道模型（开普勒根数加 J2 长期摄动，用 CelesTrak 两行根数），提供未来 18 小时过境预报与完整地面轨迹预览，支持一键写入 5 步多普勒频道（CH-991～CH-995，含 ISS SSTV）。
  >
  > **只读备份与硬件安全保护**
  > • 支持只读备份 4 KB 出厂校准区（含 SHA-256 校验）与 2 MB 整片外置 Flash，严格禁止写入校准区、设备信息区及 OTA 通道。
  >
  > **提示**：无线写频、实时遥测与射频 APRS 需连接开启蓝牙的 UV-K10 Pro 手台；APRS-IS 地图浏览、卫星过境预报及离线写频编辑无需硬件即可使用。

---

## 3. App Store Review Guidelines & Compliance Checklist

### 3.1 App Review Information (Copy into App Store Connect → App Review Notes)
> **Hardware Companion Note (Guideline 2.1 / 2.5):**
> BLE Asst for UV-K10 Pro is a BLE companion app for the Quansheng UV-K10 Pro handheld amateur radio transceiver.
>
> **How to test without physical radio hardware:**
> 1. **Map / APRS Tab**: Connects to public read-only APRS-IS servers to display live amateur radio stations on Apple Maps with standard APRS symbols, age filtering, and packet monitoring.
> 2. **Satellite Tab**: Computes live 18-hour amateur satellite passes (ISS, SO-50, AO-91, etc.) using your location or default coordinates and previews horizon-to-horizon ground tracks.
> 3. **Channels & Settings Tabs**: Support offline editing, JSON backup export, and offline import without a radio connected.
> 4. **Language Switching**: Settings → App Language supports instant switching across 6 languages.
>
> **Background Mode Justification (`bluetooth-central`):**
> Used strictly to maintain an active BLE connection with the UV-K10 Pro transceiver while the app is backgrounded during long read-only flash backups (2 MB) and while receiving incoming APRS AX.25 frames pushed from the radio.
>
> **Demo Account:** Not required (no user login or account creation).

### 3.2 Purpose Strings (`Info.plist` — Verified)
- `NSBluetoothAlwaysUsageDescription`: Explains BLE connection to UV-K10 Pro for telemetry, channel/settings programming, location sync, and APRS frames. *(Localized in all 6 `InfoPlist.strings` files.)*
- `NSLocationWhenInUseUsageDescription`: Explains location use for APRS map display, syncing phone coordinates to the radio, and calculating satellite passes & Doppler shift. *(Localized in all 6 `InfoPlist.strings` files.)*
- **Note**: Before final submission, verify `CFBundleDevelopmentRegion` in `Info.plist` is set to `en` if English is your primary App Store language.

### 3.3 App Privacy (Nutrition Labels)
- **Does this app collect data?** → **Yes** (Precise Location is used for app functionality; no third-party analytics, no advertising SDKs, no tracking).
- **Location → Precise Location**:
  - Purpose: **App Functionality** (local map centering, satellite pass calculation, user-initiated APRS-IS filter & BLE GPS sync).
  - Linked to User Identity: **No**.
  - Used for Tracking: **No**.
- **Required URLs** *(must be publicly accessible HTTPS pages before submission)*:
  - **Privacy Policy URL**: Host a concise static privacy policy (e.g., via GitHub Pages) stating that location and Bluetooth data stay on-device or are transmitted only when the user enables APRS-IS / radio sync, with zero third-party ad tracking.
  - **Support URL**: Link to your project support page or GitHub Issues page.

### 3.4 Export Compliance & Age Rating
- **Export Compliance (ITSAppUsesNonExemptEncryption)**:
  - Does your app use encryption? → **Yes** (standard HTTPS/TLS via Apple `URLSession` for TLE downloads and standard iOS APIs) → Qualifies for **Standard / Exempt Encryption** (`ITSAppUsesNonExemptEncryption = NO` can be added to `Info.plist` to skip the prompt on every TestFlight build).
- **Age Rating**: **4+** (no objectionable content, no gambling, no user-generated unmoderated social feed beyond standard amateur radio APRS telemetry).
- **Required Screenshots** (App Store Connect):
  - **iPhone 6.9" Display** (`1320 × 2868` or `1290 × 2796` px, Portrait) — minimum 3, recommended 5 screenshots showing: (1) Radio Home with VFO A/B, (2) APRS Map with stations, (3) Satellite Pass & Ground Track, (4) Channel Editor, (5) Radio & APRS Settings.

---

## 4. Pre-Release Hardware Verification Checklist

Run on a physical iPhone + UV-K10 Pro (`v8.02.16`) before archiving:
- [ ] Fresh install: Bluetooth & Location permission prompts appear cleanly in English (and match system/app language).
- [ ] Radio Home: VFO A/B and dual watch refresh without freezing or entering factory test mode (the stock firmware does not answer battery `0x02D1` / RSSI `0x02CF` over BLE, so neither is shown).
- [ ] Sync Time & Location (`0x02BC`): Radio clock updates, bottom-left BT GPS icon appears, and Menu `9-19` Fixed Position remains untouched.
- [ ] Channels: Read channels, edit `CH-001` frequency/name, write back → radio reboots automatically (`0x05DD`) and switches to the updated `CH-001`.
- [ ] Settings: Read Settings & APRS (`0x013000` / `0x01E000`), confirm values match the radio menu, modify a setting, write & reboot → verify persistence.
- [ ] Backup: Complete 4 KB calibration backup (`0x020000`) and 2 MB full flash backup (`0x000000..0x1FEFFF`) and export `.bin` files.
- [ ] Offline / Non-hardware check: Airplane-free cold launch without radio connected shows APRS-IS stations on Map and 18-hour passes on Satellite tab cleanly (matches App Review flow).

---

## 5. Build, Archive & Submission Steps (Xcode)

1. **Syntax & Localization Lint**:
   ```bash
   swiftc -parse $(find /Users/haowang/radio/UVK10BLE/UVK10BLE -name "*.swift")
   for f in /Users/haowang/radio/UVK10BLE/UVK10BLE/*.lproj/*.strings; do plutil -lint "$f"; done
   ```
2. **Open Project & Verify Signing**:
   - Open `/Users/haowang/radio/UVK10BLE/UVK10BLE.xcodeproj` in Xcode.
   - Select Target `UVK10BLE` → **Signing & Capabilities**: verify Team `SPL832P6J9`, Bundle ID `com.haow.uvk10ble`, and Background Mode `Uses Bluetooth LE accessories`.
   - Confirm `Version` (`1.1`) and increment `Build` (currently `4`) under **General → Identity**.
3. **Archive & Upload**:
   - Select destination **Any iOS Device (arm64)**.
   - Click **Product → Archive**.
   - In **Organizer**, click **Distribute App → App Store Connect → Upload**.
4. **TestFlight & App Store Submission**:
   - Wait for build processing in App Store Connect → test via **TestFlight** on physical iPhone.
   - Attach screenshots, Privacy Policy URL, Support URL, App Privacy answers, and Review Notes from Sections 2–3 above, then click **Add for Review → Submit to App Review**.
