[app]

title = PhotoStatus
package.name = photostatus
package.domain = org.amirtala
source.dir = .
source.include_exts = py,png,jpg,jpeg,webp,kv
version = 1.0.0

requirements = python3,kivy,pyjnius,plyer
orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.permissions = POST_NOTIFICATIONS
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
