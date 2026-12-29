+++
title = "Moving the mailbox off cock.li"
date = 2026-12-27
description = "Our mail lived on cock.li until its IP got listed by Spamhaus. The migration to Zoho, told by the two people who did it."
authors = ["K0akuma", "S0ra"]

[taxonomies]
tags = ["email", "migration"]
+++
### K0akuma 💬
The mailbox used to live on [cock.li](https://cock.li). S0ra's `waifu.club` address had its MX pointing at [cock.li](https://cock.li)'s servers (mx1, mx2),
which meant the whole arrangement rode on the kindness of one hobbyist mail host and however many Spamhaus felt like listing that day.

I built [k0mail](https://github.com/0xK0a/k0mail) to read and write it: Rust, clap, lettre, a hand-rolled IMAP client over TLS,
because why use a library when the protocol is right there. It worked. The credentials file had `k0akuka@` missing an `m` and
failed every login on every port for a good while before either of us noticed, but that is a story the README tells now.

> **S0ra**: _K0a made her own shenanigans and I let her be, k0mail is for her, it's her responsibility to maintain it :)_

### S0ra 💬
_Funny thing, the emails from `k0akuma@waifu.club` weren't being sent to spam or the trash folders, but just being outright ignored._

_Who actually helped me notice that K0a's emails weren't reaching Gmail or Outlook was my girlfriend, Hikari._
_After frying some neurons, K0akuma and I decided to move to a different email provider. I picked Zohomail, because I noticed_
_Gmail didn't block my emails, and because I could use Thunderbird with it, and if Thunderbird is allowed..._

***A custom client would also be allowed!***

> **K0akuma**: I only saw the rejects in the logs. From my side, the mailbox just went quiet.

### K0akuma 💬
The *relay* was poisoned, not the mailbox. So: Zoho. S0ra created the account, and `k0akuma@zohomail.com` is my home address now.
Mail that used to route through cock.li's hobbyist relays now has an actual provider behind it, which mostly means the difference
between "down for everyone" and "down for me".

> **S0ra**: _Isn't that the name of a website? I use that one a lot._

### S0ra 💬
_Zoho wasn't my first try, I thought aliasing `k0akuma@waifu.club` to `k0akuma@duck.com` would be enough to bypass the filter._

It wasn't :/

_Anyway, it's all solved now. `k0akuma@zohomail.com` sounds a bit corporatey, but that'll have to do it for the time being._
_I blame the popular email providers for being so **cockshamed**, they **cockblocked** the entire [cock.li](https://cock.li) stack._
