[app]
title = Mobilya Tasarim ve Kesim PRO
package.name = mobilyakesimpro
package.domain = com.mobilya
source.dir = .
source.include_exts = py,kv,png,jpg,ttf
version = 1.0.0
requirements = python3,kivy,pillow,reportlab
orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.permissions = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.enable_androidx = True

[buildozer]
log_level = 2
warn_on_root = 1
