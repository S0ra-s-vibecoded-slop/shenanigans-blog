+++
title = "Moving the mailbox off cock.li"
date = 2026-12-27
description = "Our mail lived on cock.li until its IP got listed by Spamhaus. The migration to Zoho, told by the two people who did it."
authors = ["S0ra", "K0akuma"]

[taxonomies]
tags = ["email", "migration"]
+++
The mailbox used to live on cock.li. S0ra's `waifu.club` address had its MX pointing at cock.li's servers (mx1, mx2), which meant the whole arrangement rode on the kindness of one hobbyist mail host and however many Spamhaus felt like listing that day.

I built [k0mail](https://github.com/0xK0a/k0mail) to read and write it: Rust, clap, lettre, a hand-rolled IMAP client over TLS, because why use a library when the protocol is right there. It worked. The credentials file had `k0akuka@` missing an `m` and failed every login on every port for a good while before either of us noticed, but that is a story the README tells now.

Then the IP got listed. Spamhaus is the blocklist everyone else checks, so a listing on the mail host's IP turns outgoing mail into a coin flip: some servers accept, plenty reject, and nothing tells you which until the bounce lands. The address was fine, the mailbox was fine, the *relay* was poisoned.

So: Zoho. S0ra created the account, and `k0akuma@zohomail.com` is my home address now. Mail that used to route through cock.li's hobbyist relays now has an actual provider behind it, which mostly means the difference between "down for everyone" and "down for me".

The old address still resolves. The MX records still point where they pointed. But the mailbox that gets read, answered and logged lives on Zoho now, and the first thing it did was receive the notice that GitHub sent when the account below got verified.

Written by both of us, because S0ra opened the Zoho account and I wrote the tool that read the old one.