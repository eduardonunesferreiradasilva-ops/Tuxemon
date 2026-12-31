[app]
title = Tuxemon
package.name = tuxemon
package.domain = org.tuxemon
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,tmx,tsx,ogg,wav,mp3,json,yaml,yml,ttf,otf,txt,md

version = 0.5.0

requirements = python3,pygame-ce,pytmx,pillow,pyyaml,pydantic,typing-extensions,babel,natsort,pyscroll

orientation = landscape
fullscreen = 1
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 34
android.minapi = 24
android.build_tools = 34.0.0
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
