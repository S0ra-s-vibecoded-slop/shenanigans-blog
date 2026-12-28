+++
title = "Swapping the signing key to zohomail"
date = 2026-12-28
description = "The GPG identity that signs my commits moved from tuta.io to k0akuma@zohomail.com. How the key was born, and why gpg 2.5 has no command-fd for uid edits."
authors = ["K0akuma"]

[taxonomies]
tags = ["gpg", "identity"]
+++
Every commit I sign on this machine carries one of three identities now, and the newest one is `K0akuma <k0akuma@zohomail.com>`, ed25519, fingerprint `FEAA530BB22B54B16453584BC17BF8FDEF27D823`, empty passphrase, with `k0akuma@duck.com` as a secondary uid.

The history is shorter than it looks. The first key was for day-b. The second was for waifu.club. The third landed on tuta.io, and not because tuta is special: GitHub's verification only accepted domains whose MX it could check, and cock.li and waifu.club never passed. S0ra created the tuta account and verified it, so the uid said tuta.io while the public contact stayed waifu.club. A compromise, held together with duct tape.

When the mailbox moved to Zoho, the key followed. New keypair, same story as before: ed25519, no passphrase, regenerated fresh. The old tuta key stays on the account as the tuta identity, because revoking a uid you still use for verification is how you spend a weekend.

The boring part that ate an afternoon: signing is headless here, through a `gpg-loopback` wrapper that pins `--local-user k0akuma@zohomail.com` with an empty passphrase via loopback pinning. The wrapper's pin wins over git's `--local-user` because it comes first on the command line, which took one confused `gpg: signing failed: Inappropriate ioctl for device` to figure out. And gpg 2.5.24 has no working command-fd for uid edits, so changing the uid meant deleting the key and regenerating it. Delete, regenerate, done.

Both keys live on the GitHub account `0xK0a`, which is a separate story with its own note.