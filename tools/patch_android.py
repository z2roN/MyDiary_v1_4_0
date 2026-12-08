# Capacitor 가 만든 android 프로젝트에 아이콘·이름·버전·고정 서명 키를 넣습니다.
import os, re, shutil, sys
app = sys.argv[1]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = os.path.join(app, "android", "app", "src", "main", "res")
src = os.path.join(root, "icons", "android")
n = 0
for dens in os.listdir(src):
    d = os.path.join(res, dens)
    os.makedirs(d, exist_ok=True)
    for f in os.listdir(os.path.join(src, dens)):
        shutil.copy(os.path.join(src, dens, f), os.path.join(d, f)); n += 1
bg = os.path.join(res, "values", "ic_launcher_background.xml")
os.makedirs(os.path.dirname(bg), exist_ok=True)
with open(bg, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#7A5238</color>\n</resources>\n')
print("icons copied:", n)

gr = os.path.join(app, "android", "app", "build.gradle")
t = open(gr, encoding="utf-8").read()
t = re.sub(r"versionCode\s+\d+", "versionCode 3", t)
t = re.sub(r'versionName\s+"[^"]*"', 'versionName "1.2.0"', t)
shutil.copy(os.path.join(root, "keystore", "mydiary.keystore"), os.path.join(app, "android", "app", "mydiary.keystore"))
if "signingConfigs.mydiary" not in t:
    sc = ("    signingConfigs {\n        mydiary {\n            storeFile file('mydiary.keystore')\n            storePassword 'mydiary-app'\n"
          "            keyAlias 'mydiary'\n            keyPassword 'mydiary-app'\n            storeType 'pkcs12'\n        }\n    }\n")
    t, k = re.subn(r"\n(\s*)buildTypes\s*\{", lambda m: "\n" + sc + m.group(1) + "buildTypes {\n" + m.group(1) + "    debug {\n" + m.group(1) + "        signingConfig signingConfigs.mydiary\n" + m.group(1) + "    }", t, count=1)
    if not k: raise SystemExit("build.gradle 에서 buildTypes 를 찾지 못했습니다")
    t = re.sub(r"(release\s*\{)", r"\1\n            signingConfig signingConfigs.mydiary", t, count=1)
open(gr, "w", encoding="utf-8").write(t)
print("version 1.2.0 / fixed signing key set")
