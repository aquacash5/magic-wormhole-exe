import atexit
import os
import ssl
import sys
import tempfile

TLS_WEBSERVER_AUTH = "1.3.6.1.5.5.7.3.1"
X509_CERT = "x509_asn"


def _setup_windows_ca_bundle():
    if sys.platform != "win32":
        return

    if os.environ.get("SSL_CERT_FILE"):
        return

    pem_blocks = "".join(
        ssl.DER_cert_to_PEM_cert(der_bytes)
        for der_bytes, encoding, trust in ssl.enum_certificates("ROOT")
        if encoding == X509_CERT and (trust is True or TLS_WEBSERVER_AUTH in trust)
    )

    if not pem_blocks:
        return

    base_dir = getattr(sys, "_MEIPASS", None)
    if base_dir and os.path.isdir(base_dir):
        cert_path = os.path.join(base_dir, "win_roots.pem")
        with open(cert_path, "w", encoding="ascii") as f:
            f.write(pem_blocks)
    else:
        fd, cert_path = tempfile.mkstemp(prefix="win_roots_", suffix=".pem")
        with os.fdopen(fd, "w", encoding="ascii") as f:
            f.write(pem_blocks)
        atexit.register(_cleanup_file, cert_path)

    os.environ["SSL_CERT_FILE"] = cert_path


def _cleanup_file(path: str):
    try:
        os.remove(path)
    except OSError:
        pass


_setup_windows_ca_bundle()
