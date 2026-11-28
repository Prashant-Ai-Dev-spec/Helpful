[app]
title = SysService
package.name = sysservice
package.domain = com.sys
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3,requests
p4a.bootstrap = service_only
p4a.branch = v2024.01.21
orientation = portrait
android.permissions = FOREGROUND_SERVICE,RECEIVE_BOOT_COMPLETED,READ_LOGS,SYSTEM_ALERT_WINDOW,BIND_ACCESSIBILITY_SERVICE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.release_artifact = apk
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
