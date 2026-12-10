# Magic Wormhole Exe Creator

This project is designed to create a Windows executable for the
[magic-wormhole](https://github.com/magic-wormhole/magic-wormhole) Python project.

[![Chocolatey package](https://repology.org/badge/version-for-repo/chocolatey/magic-wormhole.svg)](https://repology.org/project/magic-wormhole/versions)  
[![Scoop package](https://repology.org/badge/version-for-repo/scoop/magic-wormhole.svg)](https://repology.org/project/magic-wormhole/versions)  
[![WinGet package](https://repology.org/badge/version-for-repo/winget/magic-wormhole.svg)](https://repology.org/project/magic-wormhole/versions)

## ✅ Verify Attestation

With Github Artifact Attestation, the releases can be verified as being produced by the Github actions in this repository.

Verify with `gh`:

```shell
gh attestation verify ./wormhole.exe --repo aquacash5/magic-wormhole-exe
```

## ⚠️ Antivirus Detection Notice

Some antivirus engines may flag this project as potentially malicious software. Though these may be a false positive, if you believe that the accusation is legitimate **please report it immediately** to both [magic-wormhole](https://github.com/magic-wormhole/magic-wormhole/issues) and [magic-wormhole-exe](https://github.com/aquacash5/magic-wormhole-exe/issues).

### Why does this happen

There are several reasons why these executables may trigger antivirus systems:

- **PyInstaller packaging**: Bundling Python applications using [PyInstaller](https://pyinstaller.org/en/stable/) can trip up some antivirus software because it has been seen in actual malware.
- **Low file reputation**: Less frequently downloaded or unsigned executables will cause some antivirus software to flag the file as untrusted.
- **Executable compression and bundling**: Compression and bundling are tricks that are commonly employed by malicious software and are therefore considered suspicious by a lot of antivirus software.
