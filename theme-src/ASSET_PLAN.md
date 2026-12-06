# Merlin iOS Inspired — asset plan

Target: Redmi Note 9 (merlin), MIUI 13 Indonesia Stable
Build: V13.0.3.0.SJOIDXM

This is a source-workspace plan, not an installable theme yet. The manifest is a starting point and must be checked against the actual MIUI Themes importer/editor on the target phone.

## Visual direction

- Clean iOS-inspired layout, not a copy of Apple's proprietary assets.
- Light and dark friendly wallpapers with restrained gradients.
- Consistent rounded-square app icons, simple glyphs, and legible labels.
- Lock-screen artwork designed around the Redmi Note 9 display and safe areas.
- Preserve Android/MIUI status indicators and controls; visual styling must not imply iOS-only functionality.

## Planned MTZ components

| Component | Planned contents | Status |
|---|---|---|
| description.xml | Theme metadata | Starter manifest added |
| icons | Original app icon resources in MIUI's expected nested archive format | Not built |
| wallpaper | Default home and lock wallpapers | Not built |
| lockscreen | Lock-screen resources / MAML package, if supported and validated | Not built |
| com.miui.home | Launcher resources, only if needed and safely editable | Not built |
| com.android.systemui | System UI resources, only if needed and safely editable | Not built |
| preview | Theme preview images | Not built |

## Build rules

1. Use original artwork or assets with redistribution permission. Do not bundle Apple's copyrighted icons, wallpapers, fonts, or sounds.
2. Confirm actual MIUI Theme Editor output conventions before creating nested component archives.
3. Keep every component optional until it has been validated on the target ROM.
4. A ZIP with an .mtz extension is only a container; it is not proof of a valid or installable theme.
5. Do not modify framework APKs, system APKs, boot images, or compiled resources as part of theme packaging.

## Next validation

- Confirm the device codename and Android version with ADB (adb shell getprop ro.product.device and adb shell getprop ro.build.version.release).
- Check the installed Themes app version and whether local theme import is available in this region/build.
- Generate and test one low-risk component first (wallpaper or icons) before adding lock-screen or System UI components.
