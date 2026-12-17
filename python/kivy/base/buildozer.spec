[app]
title = Base
package.name = kivybase
package.domain = org.mauro
version = 0.1.0

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,ttf
source.exclude_dirs = .git,.github,.buildozer,bin,__pycache__,tests
requirements = python3,kivy==2.3.0
orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.archs = arm64-v8a
android.accept_sdk_license = True
android.debug_artifact = apk
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
