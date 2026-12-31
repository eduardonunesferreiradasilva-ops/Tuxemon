[app]
title = Tuxemon
package.name = tuxemon
package.domain = org.tuxemon
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,tmx,tsx,ogg,wav,mp3,json,yaml,yml,ttf,otf,txt,md

version = 0.5.0

requirements = hostpython3==3.11.9,python3==3.11.9,pygame==2.5.2,pytmx,pillow==10.4.0,pyyaml,pydantic==1.10.13,typing-extensions,babel,natsort,pyscroll

orientation = landscape
fullscreen = 1
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE
android.api = 34
android.minapi = 24
android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/sdk/ndk/27.3.13750724
android.accept_sdk_license = True
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
