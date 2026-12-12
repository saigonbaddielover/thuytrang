#!/usr/bin/env bash
# Install Microsoft's original Core Fonts locally via Ubuntu's package installer.
# The installer may ask you to accept the applicable font license.
set -euo pipefail
if [ "$(fc-match -f '%{family}' 'Times New Roman')" != 'Times New Roman' ]; then
    sudo apt-get install --no-install-recommends ttf-mscorefonts-installer
    fc-cache -f
fi
test "$(fc-match -f '%{family}' 'Times New Roman')" = 'Times New Roman'
fc-list 'Times New Roman' family style
