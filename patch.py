import pathlib, shutil

root = pathlib.Path('.')
jdir = root / 'android/app/src/main/java/com/azzura/pilotlab'
jdir.mkdir(parents=True, exist_ok=True)
for fname in ('NmeaNetPlugin.java', 'MainActivity.java'):
    src = root / fname
    if src.exists():
        shutil.copy(src, jdir / fname)

mf = root / 'android/app/src/main/AndroidManifest.xml'
if mf.exists():
    t = mf.read_text(encoding='utf-8')
    perms = [
        'android.permission.INTERNET',
        'android.permission.ACCESS_NETWORK_STATE',
        'android.permission.ACCESS_WIFI_STATE',
        'android.permission.CHANGE_WIFI_MULTICAST_STATE',
        'android.permission.ACCESS_FINE_LOCATION',
        'android.permission.ACCESS_COARSE_LOCATION',
        'android.permission.WAKE_LOCK',
    ]
    missing = [p for p in perms if p not in t]
    if missing:
        inject = '\n'.join(f'    <uses-permission android:name="{p}" />' for p in missing)
        t = t.replace('</manifest>', inject + '\n</manifest>')
        mf.write_text(t, encoding='utf-8')

res = root / 'android/app/src/main/res'
if res.exists():
    for d in res.glob('mipmap-*'):
        for n, src_name in (
            ('ic_launcher', 'icon.png'),
            ('ic_launcher_round', 'icon.png'),
            ('ic_launcher_foreground', 'icon_foreground.png'),
        ):
            src = root / src_name
            dst = d / (n + '.png')
            if src.exists() and dst.exists():
                shutil.copy(src, dst)
    vals = res / 'values'
    vals.mkdir(parents=True, exist_ok=True)
    (vals / 'skipper_icon.xml').write_text(
        '<resources><color name="skipper_icon_bg">#0B1E33</color></resources>',
        encoding='utf-8',
    )
    xml = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
        '    <background android:drawable="@color/skipper_icon_bg"/>\n'
        '    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n'
        '</adaptive-icon>\n'
    )
    for n in ('ic_launcher.xml', 'ic_launcher_round.xml'):
        f = res / 'mipmap-anydpi-v26' / n
        if f.exists():
            f.write_text(xml, encoding='utf-8')
print('patch ok')
