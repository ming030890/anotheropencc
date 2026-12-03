"""Setuptools configuration for platform-specific wheels bundling the Rust cdylib + .aocc model.

Because `anotheropencc` loads the Rust `cdylib` via `ctypes` (no Python C-API dependency),
a single wheel per OS/arch works across all Python 3.8+ versions (`py3-none-<platform>`).

Set `AOCC_WHEEL_PLAT_NAME` (e.g. `macosx_11_0_arm64`, `manylinux_2_28_x86_64`, `win_amd64`)
to control the wheel platform tag when building release wheels.
"""

from __future__ import annotations

import os
from pathlib import Path
from setuptools import setup
from setuptools.dist import Distribution

try:
    from wheel.bdist_wheel import bdist_wheel as _bdist_wheel
except ImportError:  # pragma: no cover
    _bdist_wheel = None


PKG_DIR = Path(__file__).resolve().parent / "anotheropencc"


def _has_bundled_native_lib() -> bool:
    return any(
        (PKG_DIR / name).is_file()
        for name in ("libanotheropencc.dylib", "libanotheropencc.so", "anotheropencc.dll")
    )


class BinaryDistribution(Distribution):
    def has_ext_modules(self) -> bool:
        return _has_bundled_native_lib() or bool(os.environ.get("AOCC_WHEEL_PLAT_NAME"))


cmdclass = {}

if _bdist_wheel is not None:

    class bdist_wheel(_bdist_wheel):
        def finalize_options(self) -> None:
            plat = os.environ.get("AOCC_WHEEL_PLAT_NAME")
            if plat and not self.plat_name:
                self.plat_name = plat
            super().finalize_options()
            if _has_bundled_native_lib() or plat:
                self.root_is_pure = False

        def get_tag(self) -> tuple[str, str, str]:
            _py, _abi, plat = super().get_tag()
            if _has_bundled_native_lib() or os.environ.get("AOCC_WHEEL_PLAT_NAME"):
                return ("py3", "none", plat)
            return ("py3", "none", "any")

    cmdclass["bdist_wheel"] = bdist_wheel


setup(
    distclass=BinaryDistribution,
    cmdclass=cmdclass,
)
