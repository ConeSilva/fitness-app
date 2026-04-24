[app]
title = FitnessDeZero
package.name = fitnessdezeroapp
package.domain = org.fitnessdezero

source.dir = .
source.include_exts = py,png,jpg,jfif,webp,kv,atlas,json,css,js,html,ico,svg,gif

source.include_patterns = FitnessDeZero/*,FitnessDeZero/**/*

# (list) List of directory to exclude (let empty to not exclude anything)
# source.exclude_dirs = .venv

version = 0.1

requirements = python3,kivy,django,pillow,requests,djangorestframework

# (str) Presplash of the application
presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
icon.filename = %(source.dir)s/data/icon.png

# Permissions
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# Android API
android.api = 31
android.minapi = 21
android.ndk = 25b

# Architecture
android.archs = arm64-v8a,armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1