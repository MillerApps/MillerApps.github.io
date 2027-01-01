# This is the source for my personal blog website
I am using the Hugo static website generator, for two reasons:
1. I'm Lazy and don't really want to make a website from scratch
2. Jekyll is not really updated anymore

> [!NOTE] 
> This repo makes use of Nix to set up a dev shell with all the needed tools for Hugo, which includes Hugo as well.
> Nix is rather cool and useful.

To use the Nix dev shell environment run:
```sh
nix develop
```

Local development and GitHub Pages use Hugo from the same `flake.lock`.
Every Monday, the **Update Nix flake** workflow runs `nix flake update`,
builds the site, and commits any lockfile changes. Pull the changes and
re-enter `nix develop` to use the updated packages.

Here are a few aspects of Hugo that really resonate with my lazy, get-things-done approach:
- Lightning-Fast Builds
- Easy to Learn
- Built-In Server & Live Reloading
- Powered by Golang
- No need to really worry about much aside from Markdown

