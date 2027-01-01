[app]
title = Tuxemon
package.name = tuxemon
package.domain = org.tuxemon
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,tmx,tsx,ogg,wav,mp3,json,yaml,yml,ttf,otf,txt,md
source.exclude_dirs = tests,bin,.buildozer,.git,.github,docs,scripts

version = 0.5.0

requirements = hostpython3==3.11.9,python3==3.11.9,android,cython==0.29.36,pygame==2.5.2,pygame-menu-ce,pytmx,pillow,pyyaml,pydantic,pydantic-core,typing-extensions,annotated-types,babel,natsort,pyscroll,cbor,websockets,packaging,requests,urllib3,certifi,charset-normalizer,idna,prompt-toolkit,wcwidth

orientation = landscape
fullscreen = 1
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 21
android.sdk_path = /usr/local/lib/android/sdk
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
p4a.branch = v2024.01.21
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
