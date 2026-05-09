# -*- mode: python ; coding: utf-8 -*-

import os
import site

site_packages = site.getsitepackages()[0]
streamlit_runtime = os.path.join(site_packages, 'streamlit', 'runtime')
streamlit_static = os.path.join(site_packages, 'streamlit', 'static')
prophet_package = os.path.join(site_packages, 'prophet')


a = Analysis(
    ['FX_Forecast.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('app/web_app.py', 'app'),
        (streamlit_runtime, './streamlit/runtime'),
        (streamlit_static, './streamlit/static'),
        (prophet_package, 'prophet'),
        ("FX.ico",".")
        ],
    hiddenimports=['yfinance', 'pandas', 'numpy', 'matplotlib', 'seaborn', 'plotly', 'statsmodels', 'sklearn', 'prophet', 'streamlit'],
    hookspath=['./hooks'],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='FX_Forecast',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='FX.ico',
)
