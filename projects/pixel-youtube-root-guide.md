---
type: reference
created: 2026-12-23
updated: 2026-12-26
author: jep
status: active
---

# Pixel 8 Pro: get ad-free, screen-off YouTube back after a phone update

**Why it breaks:** a phone update writes a fresh `init_boot` (the small startup partition Magisk lives in). Magisk goes, and the patched YouTube goes with it. Your data and the unlocked bootloader stay.

**The fix in one line:** patch `init_boot` in Magisk on the phone → flash it from this PC → flash the YouTube module in Magisk.

**Time:** about 20 minutes (the October 7 log). **Data loss:** none expected, nothing here wipes the phone.

**Next month, do Part B first.** It keeps root through the update and needs no PC.

## This month's values

Read from the phone and the download sites on 2026-12-23.

| What | Value |
| --- | --- |
| Phone | Pixel 8 Pro, codename `husky` |
| Build on the phone | `CP4A.261205.008.B2` (Android 17 QPR2, a quarterly update; patch level 2026-12-05) |
| Bootloader | unlocked |
| Root now | gone; the Magisk app is still there, version 30.7 |
| Magisk needed | **31.1**. 30.7 crashes on QPR2 ([issue 9996](https://github.com/topjohnwu/Magisk/issues/9996)); 31.1 contains the fix |
| YouTube module | `youtube-morphe-module-v21.35.448-all.zip` |
| YouTube Music module | `music-morphe-module-v9.35.54-arm64-v8a.zip` |
| Play Store blocker | `zygisk-detach-v1.24.0.zip` |

Everything is already downloaded to this PC and matches the checksums GitHub publishes:

- `D:\work\pixel-root\platform-tools\` - `adb` (talks to the phone while it is on) and `fastboot` (talks to it in bootloader mode)
- `D:\work\pixel-root\downloads-2026-12-23\` - Magisk and the three modules
- `D:\work\pixel-root\cp4a.261205.008.b2\init_boot.img` - Google's original for this build; also the undo button

## Files on the phone you must NOT pick

Your Download folder holds old files with similar names. Read the full filename every time.

| Old file                                                           | From                                                        |
| ------------------------------------------------------------------ | ----------------------------------------------------------- |
| `magisk_patched-27000_Sjiay.img`                                   | 2024, wrong partition; caused the failed flash on August 27 |
| `kernelsu_patched_20240918_100843.img`                             | 2024, a different root tool                                 |
| `magisk_patched-30700_rmHhK.img`, `magisk_patched-30700_kgBSi.img` | August and October builds                                   |
| `init_boot.img`                                                    | an older build                                              |
| `youtube-morphe-module-v21.04.223`, `v21.16.256`                   | August and October modules                                  |
| `Zygisk-Next-v4-0.9.1.1-189`, `PlayIntegrityFix_v15.7.1`           | 2024                                                        |

---

# Part A - Restore it now

## 1. Connect

1. Phone: unlock it, plug it into this PC.
2. PC: Start → type `powershell` → right-click **Windows PowerShell** → **Run as administrator**. (Your Windows account needs that to open `D:\work`.)
3. Paste:

```powershell
cd D:\work\pixel-root\platform-tools
$env:Path = "$PWD;$env:Path"
.\adb devices
```

   The `.\` in front of `adb` and `fastboot` matters: PowerShell does not run programs from the current folder without it. The middle line makes both forms work until you close the window.

4. Phone: if **Allow USB debugging?** appears, tick **Always allow from this computer** → **Allow**. Run `.\adb devices` again.

**Good:** a serial number followed by `device`.
`unauthorized` → the phone is waiting for that tap. Empty list → Settings → System → Developer options → **USB debugging** ON, replug.

## 2. Put the new files on the phone

Paste all of it. The YouTube file is 391 MB, so give it a moment.

```powershell
.\adb install -r ..\downloads-2026-12-23\Magisk-v31.1.apk
.\adb push ..\downloads-2026-12-23\youtube-morphe-module-v21.35.448-all.zip /sdcard/Download/
.\adb push ..\downloads-2026-12-23\music-morphe-module-v9.35.54-arm64-v8a.zip /sdcard/Download/
.\adb push ..\downloads-2026-12-23\zygisk-detach-v1.24.0.zip /sdcard/Download/
```

**Good:** `Success` once, then `1 file pushed` three times.

Install Magisk this way instead of using the app's own update button: an in-app 31.0 → 31.1 update went into a reinstall loop for one user ([issue 10202](https://github.com/topjohnwu/Magisk/issues/10202)).

## 3. Patch `init_boot` (on the phone)

Magisk 31.1 fetches the Husky file itself. The 4 GB download is no longer needed.

1. Open **Magisk**. On the Magisk card, tap **Install**.
2. Tap **Patch firmware / image**.
3. Select **Download latest Pixel factory image**.
4. **Stop and read the line under it.** It must say `CP4A.261205.008.B2`, the same as Settings → About phone → **Build number**. If Magisk cannot find your build it offers the newest one instead, and that would be wrong.
5. Tap **OK**. Wait for `Output file is written to` and a name like `magisk_patched-31100_XXXXX.img`. The five letters are random.

**Option missing, or the build does not match?** Same screen, choose **Enter image URL** and paste:

```
https://dl.google.com/dl/android/aosp/husky-cp4a.261205.008.b2-factory-b9c1c892.zip
```

**That fails too?** Push the original from this PC, then choose **Select from storage** and pick it:

```powershell
.\adb push ..\cp4a.261205.008.b2\init_boot.img /sdcard/Download/init_boot-cp4a.261205.008.b2.img
```

## 4. Copy the patched file to the PC

```powershell
$f = (.\adb shell "ls -t /sdcard/Download/magisk_patched-31100_*.img | head -1").Trim()
$f
.\adb pull $f ..\cp4a.261205.008.b2\patched.img
(Get-Item ..\cp4a.261205.008.b2\patched.img).Length
```

**Both must be true before you continue:**

1. The name contains `31100`.
2. The last line is `8388608`. If it says `67108864`, that is the wrong partition: stop.

## 5. Flash it

```powershell
.\adb reboot bootloader
```

Wait for the bootloader screen (it says **Fastboot Mode**), then:

```powershell
.\fastboot devices
.\fastboot flash init_boot ..\cp4a.261205.008.b2\patched.img
.\fastboot reboot
```

**Good:** `Sending 'init_boot_b'` ... `OKAY`, then `Writing 'init_boot_b'` ... `OKAY`. The last letter can be `a` or `b`.
`fastboot devices` prints nothing → try another USB port or cable, run it again.
Any `FAILED` → do not retry with another file. Run `.\fastboot reboot`; the phone starts as it was. Send me the text.

The orange "bootloader is unlocked" warning at startup is normal.

## 6. Finish Magisk

1. Unlock the phone, wait a minute, open **Magisk**.
2. If it says **Requires additional setup**, tap **OK**. The phone reboots by itself.
3. Home must show **Installed: 31.1 (31100)**.
4. Settings (inside Magisk) → **Zygisk** ON.

**YouTube icon gone?** Expected and harmless. A leftover script from the older module hides the factory YouTube. Step 7 installs it again.

## 7. Flash the modules (on the phone)

Your modules from August and October should reappear in the list, because they live in the data area. The old YouTube one will not work with this build, so flash the new one over it.

Ignore the **Update**, **Remove** and **Action** buttons. `Needs reflash` on YouTube Morphe and Music Morphe is expected here.

1. Magisk → **Modules** → **+** (Install from storage) → `youtube-morphe-module-v21.35.448-all.zip` → **OK**.
2. Read the last lines:
   - `Done. No need to reboot.` → continue.
   - `Reboot and reflash the module!` → **reboot, then flash the same file again.** This is designed behaviour: the first pass moves the factory YouTube out of the way, the second installs.
3. Same again with `music-morphe-module-v9.35.54-arm64-v8a.zip`. It replaces the newer Music (9.51.51) that the Play Store installed today.
4. Same again with `zygisk-detach-v1.24.0.zip`. It stops the Play Store from overwriting both apps. Your list from August should survive.
5. Shamiko says `Unsupported environment`: it no longer works here, so Magisk's own hiding takes over. Modules → **Shamiko** switch OFF. Then Settings → **Enforce DenyList** ON. Your 14 entries (banking and other apps) are still in the list.
6. **Reboot.**

## 8. Check it

1. After the reboot, wait one minute. The module attaches itself shortly after startup.
2. YouTube → your picture → **Settings** → a **Morphe** entry is there.
3. Play a long video: no ad.
4. Lock the screen: the sound continues.
5. If your SponsorBlock and DeArrow choices are gone, set them again under **Morphe**.
6. Play Store → YouTube → three dots → **Enable auto update** OFF. Same for YouTube Music.
7. Open each banking app once.

---

# Part B - Next month: keep root through the update, no PC

Automatic system updates are already off on your phone, so updates wait for you. Do this **before the restart**.

1. Check [Magisk releases](https://github.com/topjohnwu/Magisk/releases). Quarterly updates (March, June, September, December) are the risky ones: wait until Magisk's notes say it supports them.
2. Settings → System → Software updates: download and install the update.
3. **When it offers Restart now, do not tap it.**
4. Magisk → **Install** → **Install to inactive slot (After OTA)** → **OK**. The phone keeps two copies of the system (slots); this puts Magisk into the freshly updated one.
5. When it finishes, go back to the update screen → **Restart now**.
6. Open YouTube and check for **Morphe**. Missing → Magisk → Modules: if YouTube Morphe says **Needs reflash**, flash the newest module (step 7).

Restarted too early? Nothing is damaged. Do Part A with the new month's values.

## Where next month's files come from

| What | Where | Pick |
| --- | --- | --- |
| Your build | Settings → About phone → Build number | write it down first |
| Factory image | [developers.google.com/android/images](https://developers.google.com/android/images#husky) → "husky" for Pixel 8 Pro | the row with **your exact build**; copy its link for **Enter image URL** |
| Magisk | [github.com/topjohnwu/Magisk/releases](https://github.com/topjohnwu/Magisk/releases) | `Magisk-v….apk`; skip `app-debug.apk` |
| YouTube and Music | [github.com/j-hc/revanced-magisk-module/releases](https://github.com/j-hc/revanced-magisk-module/releases) | names with **`-module-`** ending in `.zip`; Music = **`arm64-v8a`** |
| zygisk-detach | [github.com/j-hc/zygisk-detach/releases](https://github.com/j-hc/zygisk-detach/releases) | the `.zip` |

**Trap:** the top release on the YouTube page often has no YouTube in it. Today's (`20221139`) holds only Google Photos and Twitter; YouTube is one below (`20221138`). Scroll down to the newest one that lists `youtube-morphe-module`. Direct link to the current one: [youtube-morphe-update.json](https://raw.githubusercontent.com/j-hc/revanced-magisk-module/update/youtube-morphe-update.json), the `zipUrl` line.

No links from anywhere else. Sites named "revanced download" or "youtube mod apk" are not the source.

---

# If something goes wrong

| What you see | Do this |
| --- | --- |
| Phone keeps restarting | Leave it alone for a few rounds. After two failed starts Magisk turns all modules off by itself |
| Still restarting | Restart; hold **Volume Down** some seconds before the animation appears, release when it appears. All modules off |
| Still stuck | **Undo:** phone off → hold **Power + Volume Down** → Fastboot Mode → run the undo command below. Back to normal, unrooted, data kept |
| It starts, but apps crash or the phone is unstable | Magisk → Modules → switch off the last module you flashed → reboot |
| A banking app complains about root | Check that Shamiko is OFF and Enforce DenyList is ON (step 7.5). Still complaining: tell jep which app |
| A module says **Needs reflash** | Flash the newest version of it (step 7) |
| Ads are back, no update happened | Play Store replaced the app. Flash the YouTube module again, check step 8.6 |
| Play Store still offers an update for YouTube | Magisk → **Superuser** → **+** → **Shell** ON, then run the detach command below |
| Play Store says **Your device isn't compatible** and **Fix device** → **Lock bootloader** | Close it. Locking wipes the phone. The app is blocked because the bootloader is unlocked; use its website, or ask jep to verify and install the app file |
| `not big enough` while flashing | Wrong file, nothing was written. Back to step 4 |
| Magisk Home shows no installed version after flashing | Wrong image was patched. Back to step 3, check the build |

Undo command (December build only):

```powershell
cd D:\work\pixel-root\platform-tools
.\fastboot flash init_boot ..\cp4a.261205.008.b2\init_boot.img
.\fastboot reboot
```

Detach command (the one used in August; it takes effect without a reboot):

```powershell
cd D:\work\pixel-root\platform-tools
.\adb shell "su -c '/data/adb/modules/zygisk-detach/detach detach com.google.android.youtube com.google.android.apps.youtube.music'"
```

**Never:** lock the bootloader while rooted (`fastboot flashing lock` wipes the phone and can leave it unable to start). Never flash a patched file from someone else or from another build.

---

# What is proven and what is not

- **Read from the phone today:** build, unlocked bootloader, missing root, Magisk 30.7, YouTube 21.18.164 (factory), Music 9.51.51, the Download folder.
- **Read from source code:** every Magisk 31.1 button name, the build fallback in step 3, the two-pass message in step 7.
- **Dry-run on this PC:** connecting, pushing, pulling, the size check.
- **Worked on 2026-12-24:** installing Magisk 31.1, patching, flashing. **Worked by 2026-12-26:** all of Part A, reported by Idi and read from the phone. The flash commands are the ones that worked on this PC on October 7.
- **Found on 2026-12-24:** Shamiko reports `Unsupported environment` on Magisk 31.1 + Android 17 QPR2, with Zygisk on and enforcement off. Whether Magisk's own hiding satisfies every banking app is untested.
- **Not re-tested:** the detach command on version 1.24.0; it worked on 1.23.2.
- **Confirmed on 2026-12-24:** the vanishing YouTube icon (step 6). Two scripts from August hide the factory YouTube and Music.

# Log

- 2026-08-27 first root on the laptop: Magisk 30.7, YouTube 21.04.223. Background audio confirmed by Idi.
- 2026-08-28 Shamiko, zygisk-detach, YetAnotherBootloopProtector (turns modules off if the phone cannot start), YouTube Music added.
- 2026-10-07 redone on this PC after the September update, build `CP3A.260905.009`: YouTube 21.16.256, Music 9.20.53.
- 2026-12-23 build `CP4A.261205.008.B2`: guide written, files staged. **Restore finished by Idi, reported working 2026-12-26.** Read from the phone: YouTube 21.35.448, Music 9.35.54, zygisk-detach 1.24.0 on, Shamiko off, Enforce DenyList on.
