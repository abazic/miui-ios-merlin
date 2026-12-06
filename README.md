# miui-ios-merlin

A workbench for building an iOS-inspired MIUI theme for the Redmi Note 9
(codename: `merlin`), targeting MIUI Global 13.0.3.

> **Status:** starter tooling only. This repository does not yet contain a
> verified MIUI 13.0.3 base MTZ or modified theme resources. A valid ZIP
> archive is not automatically a valid/installable MIUI theme.

## Target device

- Device: Redmi Note 9 (`merlin`)
- ROM reported by the maintainer: MIUI Global 13.0.3
- Region/build suffix still needs confirmation from the full MIUI build
  string in Settings > About phone (for example, `MIXM` or another suffix).
- Development host: Arch Linux; browser-based asset editing is possible.

## Linux setup (Arch)

Install the basic tools:

```bash
sudo pacman -Syu --needed python python-pillow unzip zip 7zip git android-tools gimp
```

Create a local workspace:

```bash
mkdir -p ~/MIUI-iOS/{base,work,output,assets,backup}
```

## MTZ helper

The helper in `tools/mtz_tool.py` operates on the **outer archive only**.
It deliberately does not modify nested ZIP components, MAML, XML, APKs, or
compiled Android resources.

Inspect an existing theme:

```bash
python tools/mtz_tool.py inspect ~/MIUI-iOS/base/original.mtz
```

Extract the outer MTZ container:

```bash
python tools/mtz_tool.py extract \
  ~/MIUI-iOS/base/original.mtz \
  ~/MIUI-iOS/work
```

Repack a working directory:

```bash
python tools/mtz_tool.py build \
  ~/MIUI-iOS/work \
  ~/MIUI-iOS/output/iOS_18_Redmi_Note_9.mtz
```

The build command checks ZIP CRC integrity. It does **not** certify that the
package follows every MIUI Theme Store schema or that the target ROM accepts it.

## Web-based asset editing

- [Photopea](https://www.photopea.com/) — create/edit PNG and wallpaper assets
  in Firefox without installing a desktop graphics editor.
- Keep original resource filenames, dimensions, transparency, and density
  conventions when replacing assets in a known-good base theme.
- Do not copy iOS proprietary assets wholesale. Use original or appropriately
  licensed artwork inspired by the general visual style.

## Safe development sequence

1. Obtain a known-good MTZ that is compatible with the exact MIUI Global
   13.0.3 build on the target phone.
2. Back up the original MTZ and record its source/license.
3. Inspect the outer archive and inventory nested components.
4. Make one reversible change at a time, starting with wallpaper/icons.
5. Preserve all filenames and metadata unless the component format is known.
6. Validate archive integrity, then test through the supported Themes import
   flow if the ROM exposes it.
7. Keep a recovery path: retain the original theme and avoid framework/system
   modifications for this project.

## Device build identification

Connect the phone with USB debugging enabled:

```bash
adb devices
adb shell getprop ro.product.device
adb shell getprop ro.build.version.incremental
adb shell getprop ro.build.version.release
```

Please record the **complete MIUI version string**, including its suffix.
"MIUI Global 13.0.3" alone is not enough to identify the exact regional build.

## Current limitations

- No MTZ base file is committed; users should not upload proprietary themes
  without checking their redistribution rights.
- No icon mapping, lock-screen MAML, SystemUI, or Settings resources have
  been changed yet.
- Control Center and some system surfaces may not expose all styling through
  third-party themes. A theme cannot replace MIUI system behavior with iOS
  behavior.
- A successful ZIP/CRC check is not an installation compatibility test.
