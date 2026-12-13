# dotfiles

Supported OSes: Arch Linux, Debian 13, Ubuntu 24.04, Apple Silicon macOS.

zsh, nvim, git, wezterm, alacritty, fastfetch, niri, dms

```sh
git clone https://github.com/dnexdev/dotfiles ~/dotfiles
bash ~/dotfiles/install.sh
```

That sets up packages and configs only. On your own machines add `--personal` (git identity,
ssh, Tailscale, Syncthing, sshd) and `--hub=<ssh alias>` for the machine to pair with; once
Syncthing has brought `private/` over, both are read from there.
