from PyInstaller.utils.hooks import (
    collect_data_files,
    collect_submodules,
    copy_metadata,
    logger,
)

hiddenimports = [
    "twisted.internet.ssl",
    "twisted.internet._sslverify",
    "twisted.internet.endpoints",
    "twisted.protocols.tls",
    "OpenSSL",
    "OpenSSL.SSL",
    "OpenSSL.crypto",
    "service_identity",
    "service_identity.pyopenssl",
    "cryptography",
]

hiddenimports += collect_submodules("twisted.plugins")
hiddenimports += collect_submodules("twisted.internet")

datas = collect_data_files("twisted", include_py_files=True)
datas += copy_metadata("Twisted")
datas += copy_metadata("pyOpenSSL")
datas += copy_metadata("service-identity")
datas += copy_metadata("cryptography")

try:
    datas += collect_data_files("certifi")
    hiddenimports.append("certifi")
except Exception as e:
    if "not found" in str(e).lower() or isinstance(e, ImportError):
        logger.warning("certifi not installed; skipping CA bundle collection.")
    else:
        raise
