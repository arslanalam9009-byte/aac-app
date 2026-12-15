[app]
title = AAC App
package.name = aacapp
package.domain = org.aac.app
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = hostpython3==3.12.8,python3==3.12.8,kivy==2.3.1,plyer
orientation = portrait
fullscreen = 0
android.api = 31
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.build_tools = 34.0.0
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
