#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup
import os

APP = ['gui_app.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': False,
    'packages': ['tkinter'],
    'excludes': ['matplotlib', 'scipy', 'numpy', 'pandas'],
    'iconfile': 'icon.icns',  # macOS图标，如果需要
}

setup(
    name='JSONFormatter',
    version='1.0.0',
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)

# 注意：这个setup.py主要用于macOS打包，Windows打包我们使用PyInstaller
