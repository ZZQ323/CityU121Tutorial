import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

p = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v2.html"
h = io.open(p, encoding="utf-8").read()

# 1) typography: 9.5pt body, tighter leading, 7mm margins
typo = [
    ("margin: 8mm 8mm 6mm 8mm;", "margin: 7mm 7mm 6mm 7mm;"),
    ("font-size: 10pt; line-height: 1.1;", "font-size: 9.5pt; line-height: 1.06;"),
    ('pre { font-family: Consolas, "Courier New", monospace; font-size: 10pt;',
     'pre { font-family: Consolas, "Courier New", monospace; font-size: 9.5pt;'),
    ("h2 { font-size: 10.6pt;", "h2 { font-size: 10.2pt;"),
    ("h3 { font-size: 10pt;", "h3 { font-size: 9.8pt;"),
    (".how { font-size: 9.6pt;", ".how { font-size: 9.2pt;"),
    (".foot { font-size: 9.4pt;", ".foot { font-size: 9pt;"),
    (".tag { font-size: 9.4pt;", ".tag { font-size: 9pt;"),
]

# 2) content trims (side B mainly)
trims = [
    ("properties: signature-main &gt; signature-aggressive in identity protection + g,p negotiation; anonymity: sig-main, pk-main, pk-aggressive (NOT symmetric-main); plausible deniability: the pk variants (proofs are MACs)",
     "properties: sig-main &gt; sig-aggressive in identity protection + g,p negotiation; anonymity: sig-main, pk-main, pk-aggressive; plausible deniability: the pk variants (proofs are MACs)"),
    ("revocation: CRL (CA-signed, periodic &rarr; staleness gap) vs OCSP (timely, CA = bottleneck); trust: browser = Structured/Oligarchy (rogue-CA risk), PGP = Anarchy, org = Monopoly; a malicious CA mints a cert for the domain &rarr; MITM",
     "revocation: CRL (periodic &rarr; staleness gap) vs OCSP (timely, CA = bottleneck); trust: browser = Structured/Oligarchy (rogue-CA risk), PGP = Anarchy, org = Monopoly; a malicious CA mints a cert for the domain &rarr; MITM"),
    ("fix: keep a cheap exchange first and push the cost to the client",
     "fix: cheap exchange first, cost pushed to the client"),
    ("SSL default = <b>server authentication only</b> (one-way) + confidentiality + integrity; Cert_B is in the clear &rarr; the server is NOT anonymous; msg 4 Finished = key confirmation + h(msgs) anti-tamper",
     "SSL default = <b>server authentication only</b> (one-way) + confidentiality + integrity; Cert_B is in the clear &rarr; not anonymous; msg 4 Finished = key confirmation"),
    ("MAC(pw, s) &check; (key = salt, one-way); E(s, pw) &cross; (peelable); guesses: no feedback &rarr; space/2, per-character feedback &rarr; len &times; alpha/2",
     "MAC(pw, s) &check; (key = salt); E(s, pw) &cross; (peelable); guesses: no feedback &rarr; space/2, per-character feedback &rarr; len &times; alpha/2"),
    ("challenge-response OTP: the server sends R, the token shows H(R,K), K only in token+server &rarr; authenticates possession + PIN; TOTP: H(T,K), T = unix/30, needs clock sync &rarr; authenticates the token only; phishing-resistant = one-time credentials + a 2nd factor HAVE",
     "challenge-response OTP: the server sends R, the token shows H(R,K), K only in token+server &rarr; authenticates possession + PIN; TOTP: H(T,K), T = unix/30, needs clock sync &rarr; the token only; phishing-resistant = one-time credentials + a 2nd factor HAVE"),
    ("TTL trick: the packet dies one hop <b>behind</b> the filter &rarr; \"time exceeded\" = open; a proxy resets the TTL &rarr; Firewalk goes blind; placement: internet-facing services &rarr; DMZ, a VPN gateway replaces dial-in RAS",
     "TTL trick: the packet dies one hop <b>behind</b> the filter &rarr; \"time exceeded\" = open (a proxy resets the TTL &rarr; Firewalk blind); placement: internet-facing &rarr; DMZ"),
    ("3G fixes: mutual authentication, separate integrity key IK, no key reuse, no triple replay (SQN), AES, encryption extended to the base-station controller; GSM + 3G common: user authentication, air-interface confidentiality, identity anonymity (IMSI)",
     "3G fixes: mutual auth, separate integrity key IK, no key reuse, no triple replay (SQN), AES, encryption to the base-station controller; GSM + 3G common: user auth, air-interface confidentiality, identity anonymity (IMSI)"),
]

miss = 0
for a, b in typo + trims:
    if a in h:
        h = h.replace(a, b)
    else:
        miss += 1
        print("MISS:", a[:70])

io.open(p, "w", encoding="utf-8").write(h)
print("done, misses =", miss)
