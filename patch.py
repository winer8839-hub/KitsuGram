import re, shutil, pathlib
res = pathlib.Path('tg/TMessagesProj/src/main/res')
for f in res.glob('values*/strings.xml'):
    t = f.read_text(encoding='utf-8')
    t = re.sub(r'(<string name="AppName(?:Beta)?">)[^<]*', r'\1KitsuGram', t)
    f.write_text(t, encoding='utf-8')
for d in ['mdpi','hdpi','xhdpi','xxhdpi','xxxhdpi']:
    shutil.copy(f'icons/{d}.png', res/f'mipmap-{d}/ic_launcher.png')
    shutil.copy(f'icons/{d}_round.png', res/f'mipmap-{d}/ic_launcher_round.png')
for n in ['ic_launcher','ic_launcher_round']:
    (res/f'mipmap-anydpi-v26/{n}.xml').unlink()
def sub(path, old, new):
    p = pathlib.Path(path); t = p.read_text()
    assert old in t, (path, old)
    p.write_text(t.replace(old, new))
sub('tg/gradle.properties', 'APP_PACKAGE=org.telegram.messenger', 'APP_PACKAGE=org.kitsugram.messenger')
sub('tg/gradle.properties', '-Xmx8g', '-Xmx6g')
sub('tg/TMessagesProj_App/google-services.json', '"org.telegram.messenger', '"org.kitsugram.messenger')
sub('tg/TMessagesProj_App/build.gradle', 'abiFilters "armeabi-v7a", "arm64-v8a", "x86", "x86_64"', 'abiFilters "arm64-v8a"')
